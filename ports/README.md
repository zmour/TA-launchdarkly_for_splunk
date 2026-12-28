# LaunchDarkly: Microsoft Sentinel, Google SecOps and Elastic

The same data source as the Splunk add-on of this repository, for three other platforms.

| Platform | What is here |
|---|---|
| Microsoft Sentinel | `sentinel/Solutions/LaunchDarkly`: CCF connector, 1 parser(s), 2 analytic rules, 1 hunting query |
| Google SecOps | `google-secops/launchdarkly`: response integration (Ping, Search Audit Log) |
| Elastic | [`launchdarkly`](https://github.com/zmour/integrations/tree/add-launchdarkly-integration/packages/launchdarkly) |

**Not tested on a real LaunchDarkly account, Sentinel workspace or SecOps instance yet.** The checks below ran offline.

## What became of the Splunk add-on

| Splunk | Microsoft Sentinel |
|---|---|
| Input and source type `launchdarkly:audit` | Table `LaunchDarkly_Audit_CL`, filled by the CCF connector |
| CIM mapping (Change) | Parsers `LaunchDarklyAuditEvent`, with ASIM-style field names |
| Encrypted account | Secure parameters of the connector |
| Proxy, log level | Dropped: the collection runs in Azure |
| Position in the KV store | Dropped: Sentinel keeps the time window |

Detections are new, the add-on had none:

- **Access token created or modified** (Medium): An access token gives lasting access to every flag its role can reach. Review tokens that nobody announced.
- **Burst of flag changes in production** (Medium): One actor changed at least 20 production resources in one hour. This can be a bad release script or a stolen token.

## Checks

| Check | Result |
|---|---|
| Azure-Sentinel local validation (39 checks or more) | no failure; the .NET tests were skipped, no .NET here |
| KQL of the transforms, parsers, rules and hunting queries, with the Kusto language service | no error |
| ARM-TTK, run by the V3.1 packager | 50 passed, 0 failed |
| Google `mp validate` | 23 of 23 |
| Google `mp test`, with a simulated API (429, paging, wrong credentials) | all passed |
| Elastic package: pipelines, CEL program against a simulated API, package-spec | all passed; `elastic-package test` not run |

The packager looks up the Microsoft catalogue, which was not reachable. A new solution has no entry there, so the lookup was answered with an empty list.

## Limits

- The API returns at most 20 entries per call, so a very busy account needs many calls.
- The next page link is documented as a relative link by the behaviour of the Splunk add-on, not by the API reference. Check it on a real account.

## Send upstream

1. **Sentinel**: copy `sentinel/` over a fork of Azure/Azure-Sentinel, add `LaunchDarklyCCF` to `.script/tests/detectionTemplateSchemaValidation/ValidConnectorIds.json`, open the pull request. `publisherId` in `SolutionMetadata.json` must be the one of your Partner Center account.
2. **Google**: copy `google-secops/launchdarkly` to `content/response_integrations/third_party/community/` in a fork of chronicle/content-hub, sign the Google CLA, open the pull request.

LaunchDarkly is a trademark of its owner. These ports are not affiliated with or endorsed by LaunchDarkly, Microsoft, Google or Elastic.

Author: Ali Zemour (ali.zemour@gmail.com)
