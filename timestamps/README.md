# Verifiable times for the lower bounds

**Doruk Yüksel · 15 December 2026**

The [first signed inventory](bounds-001.json) identifies the three general-bound releases and the sources of two smaller formal bounds. Their original GitHub publication times and the independent receipt time have different meanings. The inventory includes SHA-256 digests of the original release files. A separate digest commits to a local index of earlier supporting files without disclosing their contents. The earlier supporting notes include superseded attempts.

| Version | Proposed coefficient | Original GitHub publication, UTC |
|---|---:|---|
| [v1.0](https://github.com/dorukyksl/erdos-982-general-bound/releases/tag/v1.0) | 0.4141 | 2026-12-15 16:20:51 |
| [v1.1](https://github.com/dorukyksl/erdos-982-general-bound/releases/tag/v1.1) | 0.41488 | 2026-12-15 16:41:52 |
| [v1.2](https://github.com/dorukyksl/erdos-982-general-bound/releases/tag/v1.2) | 0.41508 | 2026-12-15 17:05:24 |

[FreeTSA](https://freetsa.org/index_en.php) signed the aggregate SHA-256 imprint at **2026-12-15 17:12:07.517 UTC**. The signed response is [bounds-001.tsr](bounds-001.tsr). The request, including its nonce, is [bounds-001.tsq](bounds-001.tsq). The time refers to this digest. It does not certify the discovery date, authorship, priority or proof correctness.

## Independent checks

Install Python 3 and OpenSSL 3 or later with the ts command. From this directory run

~~~sh
python3 stamp.py verify bounds-001.json bounds-001.tsq bounds-001.tsr
openssl ts -reply -in bounds-001.tsr -text
openssl ts -verify -in bounds-001.tsr -data bounds-001.json -CAfile root.pem
openssl ts -verify -in bounds-001.tsr -queryfile bounds-001.tsq -CAfile root.pem
~~~

Compare the supplied trust anchor with the [provider's CA certificate](https://freetsa.org/files/cacert.pem). Its SHA-256 fingerprint in DER form is a6379e7cecc05faa3cbf076013d745e327bbbaa38c0b9af22469d4701d18aabc. Separately compute SHA-256 on the paper, code or archive being checked and compare with its entry in the manifest.

## New results

Before a result leaves the research directory, freeze the exact proof and checks in one file and run the first command. Keep the three files together. The second command verifies an existing receipt.

~~~sh
python3 stamp.py stamp proof.zip proof.tsq proof.tsr
python3 stamp.py verify proof.zip proof.tsq proof.tsr
~~~

[The release workflow](../.github/workflows/timestamp.yml) also runs on publication of a GitHub Release in this repository. Attach all final files to a draft before publishing. The workflow binds the release tag, exact commit and tree, server publication date, and SHA-256 of every attached file apart from the receipt itself. Only a timestamp request containing a digest and nonce is sent to the timestamp service. A successful run attaches timestamp-rfc3161.zip. If an asset or the tag changes after the receipt, verification reports a mismatch. Preserve the existing version and publish a new one. The manual workflow input allows retrying a failed run and verifying an existing release. An unavailable service or a missing receipt warrants investigation.

Local experiments, edits and unreleased commits do not trigger this workflow. The manual command above also works before publication. For a live release with a receipt, install the GitHub CLI and run

~~~sh
python3 stamp.py release dorukyksl/erdos-982-general-bound v1.2
~~~
