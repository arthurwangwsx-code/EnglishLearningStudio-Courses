# Foreground content download contract — client qualification

This contract connects a signed declaration to validated local staging. It does not enable an update channel, install an active version or prove production delivery. There are still no production trust keys, reviewed/published courses or stable content releases. Do not create a channel or replace signed bytes merely to satisfy a test.

## Official locations

The current client derives these URLs locally; a manifest cannot supply an arbitrary origin:

- Signed envelope: `https://raw.githubusercontent.com/arthurwangwsx-code/EnglishLearningStudio-Courses/master/channels/<stable-or-pilot>.json`.
- Immutable payload: `https://github.com/arthurwangwsx-code/EnglishLearningStudio-Courses/releases/download/courses-v<contentVersion>/courses.zip`.

The channel file contains the complete [v1 signature envelope](SIGNED_MANIFEST.md), not an unsigned redirect or an untyped pointer. Changing the channel selects a new authenticated sequence. The payload is the exact ZIP described in [PACKAGES.md](PACKAGES.md). The channel paths and release assets are not provisioned by documenting them.

Initial URLs have exact owner/repository/path, HTTPS, no user/password, fragment or query, and no alternate port other than 443. Package redirects may remain at the original release URL or use `release-assets.githubusercontent.com` under `/github-production-release-asset/1479453367/` with an opaque query. The redirect budget is three. Encoded path aliases, other repositories/hosts, HTTP downgrades and credential-bearing URLs are refused. Channel redirects cannot change its exact source URL. GitHub's actual production asset route still needs live qualification after a real reviewed release; source-policy failures retain old content rather than relaxing trust.

## Transfer and response bounds

- Foreground ephemeral URLSession only. Background sessions are refused because redirect admission must remain under the client delegate.
- Anonymous GET requests with no body, Cookie or Authorization. No credential/cookie storage or response cache; redirects rebuild the allowed request headers and do not forward injected headers.
- Request headers select identity encoding and no-store. Ordinary OS TLS validation stays enabled; no custom trust bypass or client authentication is supplied.
- Only HTTP200 succeeds. Partial content, Content-Range, nonidentity Content-Encoding, malformed Content-Length and ambiguous transfer/length declarations fail. Chunked responses without a length remain bounded by actual accumulated bytes.
- Channel envelope maximum is 3 MiB. The package limit and expected final length come from the authenticated manifest (at most 100 MiB). Every data chunk is checked before accumulation; final byte count and the staged ZIP's signed SHA-256 must match.
- Request timeout is 30 seconds, resource timeout 180 seconds, with no connectivity wait. This client layer makes no automatic retry/fallback. HTTP429 can expose a numeric Retry-After hint; an HTTP-date or unsupported value remains a generic retry-later state. It does not silently schedule a retry.
- Rejected or excess redirects explicitly cancel the source task as well as declining the jump; the client does not wait for the redirect response body.
- Errors carry typed categories/status only, without response bodies, learner data or CDN query tokens. Cancellation aborts the task and completes through URLSession's native completion callback, not an early simulated success.

## Admission and activation

Authenticate the envelope and scoped highest sequence before requesting the ZIP. Check the App-owned staging root and free space before the payload request and again before writing. After download, apply the exact signed ZIP, lesson, capability and media validations, with cancellation fences before each stage. A failure creates no active version, learning attempt or successful practice record.

The download API returns a staged candidate. The future installer must re-admit against the current dataset and *current persisted* sequence after network awaits, revalidate staged bytes, and commit active identity plus an installation receipt in the existing Store. Concurrent candidates do not authorize stale installs. Local rollback must not lower the highest accepted remote sequence or roll back learner records. Production key custody, UI orchestration, durable install/recovery/rollback and same-build A→B→repeatB→rollbackA remain separate gates.
