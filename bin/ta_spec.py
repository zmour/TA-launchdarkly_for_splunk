"""API description of this add-on, read by ta_core."""
ADDON = "TA-launchdarkly_for_splunk"
ROOT = "ta_launchdarkly_for_splunk"
STREAMS = {'launchdarkly_audit': {'sourcetype': 'launchdarkly:audit',
                        'spec': {'url': '{url}/api/v2/auditlog',
                                 'headers': {'Authorization': '{api_token}'},
                                 'records': 'items',
                                 'time': 'date',
                                 'id': '_id',
                                 'start': ('after', 'epoch_ms'),
                                 'order': 'desc',
                                 'page': {'type': 'url',
                                          'path': '_links.next.href',
                                          'size_param': 'limit',
                                          'size': 20}}}}
