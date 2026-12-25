import unittest

from rowguard.formats import matches


class Formats(unittest.TestCase):
    def assert_format(self, name, accepted, rejected):
        for value in accepted:
            with self.subTest(value=value):
                self.assertTrue(matches(name, value))
        for value in rejected:
            with self.subTest(value=value):
                self.assertFalse(matches(name, value))

    def test_digits(self):
        self.assert_format("digits", ["000", "1"], ["", "１", "-1", "3.4"])

    def test_postal_de(self):
        self.assert_format("postal_de", ["01067","94469"],
                           ["1234","D-12345","123456"])

    def test_zip_us(self):
        self.assert_format("zip_us", ["02108","90210-1234"],
                           ["902101234","123","12345-12"])

    def test_postal_ca(self):
        self.assert_format("postal_ca", ["K1A 0B1"],
                           ["K1A0B1","D1A 1A1","k1a 0b1"])

    def test_country2(self):
        self.assert_format("country2", ["DE","IN"],
                           ["de","GBR","1A"])

    def test_country3(self):
        self.assert_format("country3", ["DEU","IND"],
                           ["DE","usa","DE1"])

    def test_currency(self):
        self.assert_format("currency", ["EUR","USD"],
                           ["eur","EU","€"])

    def test_airport(self):
        self.assert_format("airport", ["MUC","DEL"],
                           ["EDDM","muc","MU2"])

    def test_sku(self):
        self.assert_format("sku", ["AC-123.x","a_2"],
                           ["-X","A B","a/3","xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"])

    def test_slug(self):
        self.assert_format("slug", ["new-item-2"],
                           ["New","a--b","-a","a_2"])

    def test_uuid(self):
        self.assert_format("uuid", ["123e4567-e89b-12d3-a456-426614174000"],
                           ["123e4567e89b12d3a456426614174000","123"])

    def test_hex_color(self):
        self.assert_format("hex_color", ["#123AbC"],
                           ["#abc","123456","#gg0000"])

    def test_month(self):
        self.assert_format("month", ["2026-01","2026-12"],
                           ["2026-13","2026-00","26-02"])

    def test_quarter(self):
        self.assert_format("quarter", ["2026-Q3"],
                           ["2026-Q0","2026-q2","2026-4"])

    def test_time_hm(self):
        self.assert_format("time_hm", ["00:00","23:59"],
                           ["24:00","1:00","09:60"])

    def test_time_hms(self):
        self.assert_format("time_hms", ["12:30:59"],
                           ["12:00","14:60:00","08:33:60"])

    def test_ean13(self):
        self.assert_format("ean13", ["4006381333931"],
                           ["000000000000","A006381333931"])

    def test_upc_a(self):
        self.assert_format("upc_a", ["036000291452"],
                           ["03600029145","0360002914520"])

    def test_gtin14(self):
        self.assert_format("gtin14", ["00012345678905"],
                           ["1234567890123","0001234567890x"])

    def test_container(self):
        self.assert_format("container", ["ABCU1234567"],
                           ["ABCA1234567","ABCU123456"])

    def test_vin(self):
        self.assert_format("vin", ["1HGCM82633A004352"],
                           ["1IGCM82633A004352","VIN"])

    def test_language(self):
        self.assert_format("language", ["en-GB","de"],
                           ["eng","en-gb","EN"])

    def test_mac(self):
        self.assert_format("mac", ["02:00:00:aa:bb:cc"],
                           ["00-11-22-33-44-55","00:11:22:33:44"])

    def test_revision(self):
        self.assert_format("revision", ["1.12.0"],
                           ["v1.0.0","1.2","1.2.3-beta"])

    def test_extension(self):
        self.assert_format("extension", ["csv","7z"],
                           [".csv","PDF","a/b"])

    def test_ticket(self):
        self.assert_format("ticket", ["OPS-17","A2-1"],
                           ["OPS-0","ops-1","1A-1"])

    def test_registry(self):
        from pathlib import Path
        from rowguard.formats import PATTERNS

        table = (Path(__file__).resolve().parents[1] / "docs" / "formats.md").read_text(
            encoding="utf-8")
        for name in PATTERNS:
            self.assertTrue(hasattr(self, "test_" + name))
            self.assertIn(f"| {name} |", table)
