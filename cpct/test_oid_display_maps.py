import unittest

from fpkilint.certificate_policies import policies_display_map
from fpkilint.display_maps import dn_name_component_display_map
from fpkilint.x509_backend import _OID_NATIVE_MAP


class OidDisplayMapsTests(unittest.TestCase):
    def test_no_whitespace_in_policy_oid_keys(self):
        for oid in policies_display_map:
            self.assertEqual(oid, oid.strip())
            self.assertNotIn(" ", oid, f"Unexpected space in OID key: {oid!r}")

    def test_common_pivi_and_fpki_oids_mapped(self):
        expected = {
            "2.16.840.1.101.3.2.1.3.45": "id-fpki-common-pivi-authentication",
            "2.16.840.1.101.3.2.1.3.46": "id-fpki-common-pivi-cardAuth",
            "2.16.840.1.101.3.2.1.3.47": "id-fpki-common-pivi-contentSigning",
            "2.16.840.1.101.2.1.11.59": "id-US-dod-admin",
            "2.16.840.1.101.3.2.1.12.11": "id-eca-medium-sha384",
            "2.16.840.1.101.3.2.1.12.16": "id-eca-medium-device-hardware-sha256",
            "2.16.840.1.101.3.6.7": "id-PIV-content-signing",
            "2.16.840.1.113839.0.100.18.3": "IGC PIV-I Identity",
            "2.16.840.1.114027.200.3.10.7.10": "id-emspki-nfssp-contentsigning",
            "2.16.840.1.114027.200.3.10.7.14": "id-emspki-nfssp-medium-CBP",
            "1.3.6.1.4.1.26769.10.1.12": "id-raytheon-SHA2-mediumHardware",
            "1.3.6.1.4.1.16334.509.2.13": "northrop-mediumSoftware-384",
            "1.3.6.1.4.1.24019.1.1.1.116": "TEST CertiPath medium-device-software",
            "1.3.6.1.4.1.3922.1.2.1.3": "TEST id-orc-nfissp-certpolicy-mediumAssurance",
            "1.3.6.1.4.1.15599.3.1": "ksnCommon",
            "1.3.6.1.4.1.15599.3.5": "ksnCardAuth",
            "1.3.6.1.4.1.15599.3.6": "ksnPivContentSigning",
            "1.3.6.1.4.1.15599.3.7": "ksnPiviContentSigning",
            "1.3.6.1.4.1.15599.3.8": "ksnPiviAuth",
            "1.3.6.1.4.1.15599.3.9": "ksnPiviCardAuth",
            "1.3.6.1.4.1.15599.3.10": "ksnDevice",
            "1.3.6.1.4.1.15599.3.11": "ksnDerivedPivAuth",
        }
        for oid, label in expected.items():
            self.assertEqual(policies_display_map.get(oid), label)

    def test_organization_identifier_dn_oid_mapped(self):
        native = _OID_NATIVE_MAP.get("2.5.4.97")
        self.assertEqual(native, "organization_identifier")
        self.assertEqual(dn_name_component_display_map.get(native), "Organization Identifier")
