"""Structural validator for a MyMercurie SCORM 1.2 package (zip). Needs only Python; changes nothing.

Usage:  python tools/scorm_validate.py <package.zip>        exit code 1 when there are errors
        python -I tools/scorm_validate.py <package.zip>     the same, for a zip you did not build yourself

Also imported by build_zip.py, which refuses to finish a build that has errors.

Checks (CLAUDE.md Sections 4 to 8)
  errors
    zip        unreadable or damaged; unsafe names (.., absolute, drive letter, backslash); links; too many files or too
               large when unpacked; duplicate names or names differing only by case; file names that are not plain
               lowercase ASCII (P5)
    manifest   not at the root (P1); not well-formed; contains a DOCTYPE; schema/schemaversion not ADL SCORM 1.2;
               SCORM 2004 namespaces (4.3); default organization missing; not exactly one item and one SCO; launch file is
               not index.html, is missing or is not declared; no titles; bad masteryscore; duplicate identifiers; an item
               pointing at an unknown resource; files declared but absent, or shipped but not declared (6.3)
    content    external addresses in HTML or CSS (P4); a src, href or url() that is absolute or does not exist with exactly
               that spelling (P3, P6); SCORM 2004 calls (4.3); LMS calls outside scorm12.js (rule 3); eval,
               new Function or document.write (14.1); scorm12.js not first or boot.js not last (16.4)
  warnings
    dev or build files shipped (P8); more than 5 MB unpacked (P10); zip name without _SCORM12 (4.3); external
    addresses in scripts"""
import os
import re
import stat
import sys
import zipfile
import xml.etree.ElementTree as ET

IMS, ADL = 'http://www.imsproject.org/xsd/imscp_rootv1p1p2', 'http://www.adlnet.org/xsd/adlcp_rootv1p2'
NS = {'c': IMS, 'a': ADL}
WARN_MB, MAX_MB, MAX_FILES = 5, 200, 2000
FILE_NAME = re.compile(r'^[a-z0-9][a-z0-9_.-]*$')
DEV_EXT = ('.map', '.py', '.md', '.bak', '.tpl', '.psd', '.part')
SCORM_2004 = re.compile(r'API_1484_11|cmi\.(?:completion_status|success_status|location|session_time|exit|score)\b|imscp_v1p1|adlcp_v1p3|imsss')
LMS_CALL = re.compile(r'\bLMS(?:Initialize|Finish|GetValue|SetValue|Commit|GetLastError|GetErrorString|GetDiagnostic)\b|[\'"]cmi\.')
UNSAFE_JS = re.compile(r'\beval\s*\(|\bnew\s+Function\s*\(|\bdocument\.write\s*\(')


def no_comments(js):
    """Good enough to stop a comment from raising a finding; keeps // inside addresses."""
    return re.sub(r'(?m)(^|[^:"\'])//.*$', r'\1', re.sub(r'/\*.*?\*/', '', js, flags=re.S))


def check_names(z, errs, warns):
    infos = z.infolist()
    names = [i.filename for i in infos]
    if len(infos) > MAX_FILES:
        errs.append('%d files: more than the safety limit of %d' % (len(infos), MAX_FILES))
    total = sum(i.file_size for i in infos)
    if total > MAX_MB * 1024 * 1024:
        errs.append('unpacks to %d MB: over the safety limit of %d MB' % (total // 1048576, MAX_MB))
    elif total > WARN_MB * 1024 * 1024:
        warns.append('uncompressed size %.1f MB is over %d MB' % (total / 1048576.0, WARN_MB))
    seen = {}
    for i in infos:
        n = i.filename
        # zipfile turns \ into / on Windows, so the name as stored in the zip is checked as well
        raw = getattr(i, 'orig_filename', n)
        if raw.startswith('/') or '\\' in raw or '..' in raw.replace('\\', '/').split('/') or re.match(r'^[A-Za-z]:', raw):
            errs.append('unsafe entry name: %r' % raw)
        if stat.S_ISLNK(i.external_attr >> 16):
            errs.append('link inside the zip: %r' % n)
        seen.setdefault(n.lower(), []).append(n)
        if n != 'imsmanifest.xml' and not n.endswith('/'):
            if n.split('/')[-1].startswith('.') or n.lower().endswith(DEV_EXT):
                warns.append('dev/build artefact shipped: %s' % n)
            elif not all(FILE_NAME.match(p) for p in n.split('/')):
                errs.append('file name must be lowercase letters, digits, _ - and . only: %s' % n)
    for v in seen.values():
        if len(v) > 1:
            errs.append(('duplicate entry: %r' if len(set(v)) == 1 else 'names differ only by case: %r') % (v,))
    return names


def check_manifest(z, names, errs):
    if 'imsmanifest.xml' not in names:
        errs.append('imsmanifest.xml is not at the zip root')
        return
    raw = z.read('imsmanifest.xml')
    if b'<!DOCTYPE' in raw or b'<!ENTITY' in raw:
        errs.append('imsmanifest.xml contains a DOCTYPE or ENTITY, which is not allowed')
        return
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        errs.append('imsmanifest.xml is not well-formed: %s' % e)
        return
    text = raw.decode('utf-8', 'replace')
    if re.search(r'imscp_v1p1|adlcp_v1p3|imsss|2004', text):
        errs.append('imsmanifest.xml mixes in SCORM 2004')
    if root.tag != '{%s}manifest' % IMS:
        errs.append('manifest does not use the SCORM 1.2 namespace %s' % IMS)
        return
    if not root.get('identifier'):
        errs.append('manifest has no identifier')
    if root.findtext('c:metadata/c:schema', namespaces=NS) != 'ADL SCORM':
        errs.append('metadata schema is not "ADL SCORM"')
    if root.findtext('c:metadata/c:schemaversion', namespaces=NS) != '1.2':
        errs.append('schemaversion is not 1.2')

    orgs = root.find('c:organizations', NS)
    org_ids = [o.get('identifier') for o in orgs.findall('c:organization', NS)] if orgs is not None else []
    if not org_ids or orgs.get('default') not in org_ids:
        errs.append('organizations default does not name an existing organization')
    items = list(root.iter('{%s}item' % IMS))
    if len(items) != 1:
        errs.append('one item per package is required; found %d' % len(items))
    for e in list(root.iter('{%s}organization' % IMS)) + items:
        if not (e.findtext('c:title', namespaces=NS) or '').strip():
            errs.append('%s has no title' % e.get('identifier'))
    for i in items:
        score = i.findtext('a:masteryscore', namespaces=NS)
        if score is not None and not (score.strip().isdigit() and int(score) <= 100):
            errs.append('masteryscore must be a whole number from 0 to 100, not %r' % score)

    res = root.findall('c:resources/c:resource', NS)
    listed = {f.get('href') for r in res for f in r.findall('c:file', NS)}
    scos = [r for r in res if r.get('{%s}scormtype' % ADL) == 'sco']
    for r in res:
        if r.get('{%s}scormtype' % ADL) not in ('sco', 'asset'):
            errs.append('resource %s has no valid adlcp:scormtype' % r.get('identifier'))
    if len(scos) != 1:
        errs.append('one SCO per package is required; found %d' % len(scos))
    for r in scos:
        href = r.get('href')
        if href != 'index.html':
            errs.append('the launch file must be index.html, not %r' % href)
        if href not in names:
            errs.append('launch file %r missing from zip' % href)
        if href not in listed:
            errs.append('launch file %r is not declared as a <file>' % href)
    errs += ['declared but missing: %s' % h for h in sorted(x for x in listed - set(names) if x)]
    errs += ['in zip but not declared: %s' % n for n in names
             if n != 'imsmanifest.xml' and n not in listed and not n.endswith('/')]
    ids = [e.get('identifier') for e in root.iter() if e.get('identifier')]
    if len(ids) != len(set(ids)):
        errs.append('duplicate identifiers in manifest')
    rids = {r.get('identifier') for r in res}
    errs += ['item %s points at an unknown resource' % i.get('identifier') for i in items if i.get('identifierref') not in rids]


def check_refs(name, refs, names, errs):
    """Every reference must be relative and exist with exactly this spelling: many LMS servers are case-sensitive."""
    for ref in refs:
        ref = ref.strip()
        if not ref or ref.startswith(('#', 'data:', 'blob:')):
            continue
        if re.match(r'^(?:[a-z]+:)?//', ref, re.I):
            errs.append('external reference in %s: %s (the package must work offline)' % (name, ref))
        elif ref.startswith('/'):
            errs.append('absolute reference in %s: %s' % (name, ref))
        else:
            path = os.path.normpath(os.path.join(os.path.dirname(name), re.split('[?#]', ref)[0])).replace('\\', '/')
            if path not in names:
                near = [n for n in names if n.lower() == path.lower()]
                errs.append('%s refers to %s, which is not in the package%s' % (name, ref, ' (it is spelled %s)' % near[0] if near else ''))


def check_content(z, names, errs, warns):
    for n in names:
        ext = os.path.splitext(n)[1].lower()
        if ext not in ('.html', '.css', '.js'):
            continue
        txt = z.read(n).decode('utf-8', 'replace')
        if ext == '.html':
            check_refs(n, re.findall(r'<(?!a\b)[^>]*?\b(?:src|href)\s*=\s*["\']([^"\']*)["\']', txt), names, errs)
        elif ext == '.css':
            css = re.sub(r'/\*.*?\*/', '', txt, flags=re.S)
            check_refs(n, re.findall(r'url\(\s*["\']?([^"\')]+)', css) + re.findall(r'@import\s+["\']([^"\']+)', css), names, errs)
        code = no_comments(txt) if ext == '.js' else txt
        if ext != '.css':
            m = SCORM_2004.search(code)
            if m:
                errs.append('SCORM 2004 element %s in %s' % (m.group(0), n))
            m = LMS_CALL.search(code)
            if m and n != 'assets/scorm12.js':
                errs.append('%s talks to the LMS directly (%s); only assets/scorm12.js may' % (n, m.group(0).strip('\'"')))
            m = UNSAFE_JS.search(code)
            if m:
                errs.append('%s uses %s' % (n, m.group(0).rstrip('( ')))
        if ext == '.js':
            urls = [u for u in re.findall(r'["\'](https?://[^"\'\s]+)', code) if not u.startswith('http://www.w3.org/')]
            if urls:
                warns.append('external address in %s: %s' % (n, urls[0]))
    if 'index.html' in names:
        order = re.findall(r'<script[^>]*\bsrc="([^"]+)"', z.read('index.html').decode('utf-8', 'replace'))
        if order and (order[0] != 'assets/scorm12.js' or order[-1] != 'assets/boot.js'):
            errs.append('script order: assets/scorm12.js must load first and assets/boot.js last')


def validate(zip_path):
    """Returns (errors, warnings) as two lists of plain sentences."""
    errs, warns = [], []
    try:
        with zipfile.ZipFile(zip_path) as z:
            names = check_names(z, errs, warns)
            if any('safety limit' in e for e in errs):
                return errs, warns                  # do not unpack something this large
            damaged = z.testzip()
            if damaged:
                return errs + ['damaged file in the zip: %s' % damaged], warns
            check_manifest(z, names, errs)
            check_content(z, names, errs, warns)
    except (OSError, zipfile.BadZipFile, RuntimeError) as e:
        return ['the zip cannot be read: %s' % e], warns
    if not re.search(r'_SCORM12(_WIP)?\.zip$', os.path.basename(zip_path)):
        warns.append('the zip name does not end in _SCORM12.zip')
    return errs, warns


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if len(sys.argv) != 2 or sys.argv[1] in ('-h', '--help'):
        sys.exit(__doc__)
    errs, warns = validate(sys.argv[1])
    for e in errs:
        print('ERROR  ', e)
    for w in warns:
        print('WARNING', w)
    print('%d error(s), %d warning(s)' % (len(errs), len(warns)))
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
