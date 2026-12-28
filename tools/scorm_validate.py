"""Structural validator for a MyMercurie SCORM 1.2 package (zip).

Usage:  python scorm_validate.py <package.zip>        exit code 1 when there are errors
Also imported by build_zip.py, which refuses to finish a build that has errors.

Checks (see SCORM_DEVELOPMENT_GUIDELINES.md, Sections 5, 6, 7):
  errors   unsafe entry names, manifest not at root, malformed XML, schemaversion not 1.2, case-only duplicates,
           resource without a valid adlcp:scormtype, launch file missing, declared-but-missing files,
           duplicate identifiers, item pointing at an unknown resource, external (http/https) references in
           index.html or CSS
  warnings launch file not declared, undeclared files, dev/build artefacts, package larger than 5 MB
Run with python -I when the zip is untrusted."""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = {'c': 'http://www.imsproject.org/xsd/imscp_rootv1p1p2', 'a': 'http://www.adlnet.org/xsd/adlcp_rootv1p2'}
MAX_MB = 5


def validate(zip_path):
    errs, warns = [], []
    z = zipfile.ZipFile(zip_path)
    names = z.namelist()
    for n in names:
        if n.startswith('/') or '\\' in n or '..' in n.split('/') or re.match(r'^[A-Za-z]:', n):
            errs.append('unsafe entry name: %r' % n)
    if 'imsmanifest.xml' not in names:
        return ['imsmanifest.xml is not at the zip root'], warns
    try:
        root = ET.fromstring(z.read('imsmanifest.xml'))
    except ET.ParseError as e:
        return ['imsmanifest.xml is not well-formed: %s' % e], warns
    if root.findtext('c:metadata/c:schemaversion', namespaces=NS) != '1.2':
        errs.append('schemaversion is not 1.2')
    res = root.findall('c:resources/c:resource', NS)
    if not res:
        errs.append('manifest declares no resource')
    listed = {f.get('href') for r in res for f in r.findall('c:file', NS)}
    seen = {}
    for n in names:
        seen.setdefault(n.lower(), []).append(n)
    errs += ['names differ only by case: %r' % v for v in seen.values() if len(v) > 1]
    for r in res:
        href = r.get('href')
        if r.get('{%s}scormtype' % NS['a']) not in ('sco', 'asset'):
            errs.append('resource %s has no valid adlcp:scormtype' % r.get('identifier'))
        if href not in names:
            errs.append('launch file %r missing from zip' % href)
        if href not in listed:
            warns.append('launch file %r is not declared as a <file>' % href)
    errs += ['declared but missing: %s' % h for h in sorted(listed - set(names))]
    warns += ['dev/build artefact shipped: %s' % n for n in names
              if n.split('/')[-1].startswith('.') or n.endswith(('.map', '.py', '.md', '.bak'))]
    warns += ['in zip but not declared: %s' % n for n in names
              if n != 'imsmanifest.xml' and n not in listed and not n.endswith('/')]
    ids = [e.get('identifier') for e in root.iter() if e.get('identifier')]
    if len(ids) != len(set(ids)):
        errs.append('duplicate identifiers in manifest')
    rids = {r.get('identifier') for r in res}
    errs += ['item %s points at an unknown resource' % i.get('identifier')
             for i in root.iter('{%s}item' % NS['c']) if i.get('identifierref') not in rids]
    # package must run offline: no external references in the page or the stylesheets
    for n in names:
        if n == 'index.html' or n.endswith('.css'):
            txt = z.read(n).decode('utf-8', 'replace')
            for m in re.findall(r'(?:src|href)\s*=\s*["\'](https?:)?//[^"\']+|url\(\s*["\']?(?:https?:)?//[^)]+', txt):
                errs.append('external reference in %s (package must be self-contained)' % n)
                break
    total = sum(i.file_size for i in z.infolist())
    if total > MAX_MB * 1024 * 1024:
        warns.append('uncompressed size %.1f MB is over %d MB' % (total / 1048576.0, MAX_MB))
    return errs, warns


def main():
    if len(sys.argv) != 2:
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
