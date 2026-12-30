# Using Amazon Kajal, our lesson voice

Kajal is Amazon Polly's Indian English voice, and the voice for all new MyMercurie lessons. Pronunciation rules: [CLAUDE.md](CLAUDE.md), Section 3.2.

## 1. Set up once

1. Install Python 3, Node.js and the [AWS CLI](https://aws.amazon.com/cli/), then run `pip install mutagen`.
2. Ask your AWS admin for an account that may use `polly:SynthesizeSpeech`.
3. Run `aws login` and sign in yourself. If your team uses access keys, run `aws configure` instead. Never put a key or password in this project or in a chat.

## 2. Hear a sample

```powershell
python tools/make_voice.py --sample
```

Listen to the files in `voice_sample`. Each hard word is said twice: first as Kajal says it by itself, then corrected. The command also prints the speed that matches our approved packages. The project owner agrees it once, and it goes into `tools/voice.json` as `polly.rate`.

## 3. Record a package

```powershell
python tools/make_voice.py --topic <package folder> --provider polly
```

This records every line, saves the time of each word for the animations, and builds the zip. After a change, only the changed lines are recorded again. Then listen to every clip: the tool cannot hear mistakes.

## 4. Correct a word

Add a row to `tools/pronunciation.json` and record again. The caption does not change.

| To do this | Row |
|---|---|
| Fix a sound | `{"word": "coil", "say": "koyl", "xsampa": "kOIl"}` |
| Read out other words | `{"word": "LED", "say": "el-ee-DEE", "alias": "L E D"}` |

Take the `xsampa` symbols from [Amazon's table for Indian English](https://docs.aws.amazon.com/polly/latest/dg/ph-table-english-in.html). `"` goes before the stressed part, written `\"` in the file.

## Cost and problems

- [US$16 per million characters](https://aws.amazon.com/polly/pricing/), with sound and word times charged separately. A package like the approved ones costs less than 10 US cents.
- "Unable to locate credentials": sign in again. "AccessDenied": ask your AWS admin for step 1.2.
