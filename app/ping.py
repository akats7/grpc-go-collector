import os, time, requests, json

URL1 = os.getenv("http://collector-0.112.0:4318/v1/traces")
URL2 = os.getenv("http://collector-0.133.0-newclient:4318/v1/traces")
INTERVAL = 5

payload = {
            "resourceSpans": [
              {
                "resource": {
                  "attributes": [
                    {
                      "key": "service.name",
                      "value": {
                        "stringValue": "my.service"
                      }
                    }
                  ]
                },
                "scopeSpans": [
                  {
                    "scope": {
                      "name": "my.library",
                      "version": "1.0.0",
                      "attributes": [
                        {
                          "key": "my.scope.attribute",
                          "value": {
                            "stringValue": "some scope attribute"
                          }
                        }
                      ]
                    },
                    "spans": [
                      {
                        "traceId": "5B8EFFF798038103D269B633813FC60C",
                        "spanId": "EEE19B7EC3C1B174",
                        "parentSpanId": "EEE19B7EC3C1B173",
                        "name": "I'm a server span",
                        "startTimeUnixNano": "1544712660000000000",
                        "endTimeUnixNano": "1544712661000000000",
                        "kind": 2,
                        "attributes": [
                          {
                            "key": "my.span.attr",
                            "value": {
                              "stringValue": "some value"
                            }
                          }
                        ]
                      }
                    ]
                  }
                ]
              }
            ]
          }

for i in range(100):
    payload = {"seq": i, "msg": "hello"}
    try:
        r = requests.post(URL1, json=payload, timeout=3)
        r = requests.post(URL2, json=payload, timeout=3)
    except Exception as e:
        print(i, "ERROR:", e)
    time.sleep(INTERVAL)