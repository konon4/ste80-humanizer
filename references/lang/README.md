# Language packs

A language pack adds the AI tells of one language. The skill reads `references/lang/<code>.md` before Pass 1 when the text is in that language. The code is ISO 639-1, for example `ru` or `de`.

Available packs:

- `ru.md`: corpus of Russian AI tells, from [fsbtactic-code/pishi-normalno](https://github.com/fsbtactic-code/pishi-normalno) (MIT).

To add a pack:

1. Write one section per pattern: a name, the signal, a bad example, one or two fixes, and a counterexample that is not a tell.
2. Put the source and the license in a comment at the top of the file.
3. Add the license notice to `THIRD_PARTY_NOTICES.md` if the text comes from another project.

Do not copy a pack from a project without a license, or with a license that does not allow MIT redistribution (for example GPL).
