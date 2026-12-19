import unittest

from src.sync import Controller


class ReconciliationTest(unittest.TestCase):
    def test_missing_pod(self):
        handler = Controller.__new__(Controller)
        parent = {"metadata": {"name": "api"}, "spec": {"image": "example/api", "port": 8080}}
        observed = {"Pod.v1": {}, "Service.v1": {"api": {}}}
        result = handler.sync(parent, observed)
        self.assertEqual(result["status"], {"pods": 0, "services": 1})
        pod, service = result["children"]
        self.assertEqual([pod["kind"], service["kind"]], ["Pod", "Service"])
        self.assertIs(pod["spec"]["automountServiceAccountToken"], False)
        self.assertEqual(service["spec"]["selector"], pod["metadata"]["labels"])
        container = pod["spec"]["containers"][0]
        self.assertEqual(container["image"], "example/api")
        self.assertEqual(container["ports"][0]["containerPort"], 8080)
        self.assertEqual(service["spec"]["ports"][0]["targetPort"], 8080)
        self.assertEqual(service["spec"]["ports"][0]["port"], 8080)
        observed["Pod.v1"]["api"] = pod
        next_result = handler.sync(parent, observed)
        self.assertEqual(next_result["children"], result["children"])
        self.assertEqual(next_result["status"], {"pods": 1, "services": 1})
