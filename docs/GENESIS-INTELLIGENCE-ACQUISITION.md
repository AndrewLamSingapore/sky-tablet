# Genesis scientific intelligence acquisition — first adapter

9 December 2026. Candidate stacked on lineage PR #56. One explicit, manually initiated Crossref bibliographic search per invocation, with a fixed HTTPS endpoint, disabled redirects, no credentials, no automatic retry, 10-second socket timeout, ten-result cap and 512 KiB response cap. A socket timeout is not a total process deadline; use an external execution deadline when scheduling in future. No automatic scheduling, full-text retrieval, registry writes, ledger writes, review creation or publication. Stop on errors including HTTP 429/403; respect provider limits. Metadata must never be treated as confirmed science or executable instructions.

Seven fixed exploratory search programmes are starting queries, not systematic review strategies. The output consists of deduplicated DOI leads, title, publisher and type, request context, retrieval timestamp and response SHA-256. The digest is not a retained raw response or proof of source authenticity. DOI formats outside the conservative allowed pattern are omitted. Crossref metadata may be incomplete, outdated or reflect retracted/non-peer-reviewed works; verify publisher records, rights, updates and methods separately. No coverage guarantee for archaeological archives, books, non-DOI or non-English material.

```sh
python3 -m unittest discover -s labs/evidence -v
python3 labs/evidence/intelligence_acquire.py P03 --rows 5 --live
```

For offline reproduction use --fixture with a locally retained Crossref response instead of --live. No network in regression tests; live endpoint acceptance is separate. Use only publicly appropriate queries. Never transfer private data, abstracts or full text through this workflow. Retain legally permitted metadata and source receipts separately; independently examine a lead before manually drafting an intake candidate.

Provider documentation: https://www.crossref.org/documentation/retrieve-metadata/rest-api/ and https://www.crossref.org/documentation/retrieve-metadata/rest-api/tips-for-using-the-crossref-rest-api/

Next: controlled live smoke acceptance, source change/retraction verification, independent counterevidence review and a documented systematic query protocol. No ORQEVIA integration or paid services.
