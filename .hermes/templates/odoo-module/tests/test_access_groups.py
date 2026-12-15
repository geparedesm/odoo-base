from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestAccessGroups(TransactionCase):
    """The app is granted per user: being an internal user is not enough."""

    def test_groups(self):
        manager = self.env.ref("{{name}}.group_manager")
        self.assertIn(self.env.ref("{{name}}.group_user"), manager.implied_ids)
        self.assertTrue(self.env.ref("base.user_admin").has_group("{{name}}.group_manager"))
        internal = new_test_user(self.env, login="{{name}}_internal_only", groups="base.group_user")
        self.assertFalse(internal.has_group("{{name}}.group_user"))

    def test_access_rules_name_the_module_groups(self):
        groups = self.env.ref("{{name}}.group_user") | self.env.ref("{{name}}.group_manager")
        rules = self.env["ir.model.access"].search([("model_id.model", "=like", "{{name}}.%")])
        for rule in rules:
            with self.subTest(rule=rule.name):
                self.assertIn(rule.group_id, groups)
        for model in set(rules.model_id.mapped("model")):
            internal = new_test_user(self.env, login=f"{{name}}_probe_{model}", groups="base.group_user")
            with self.subTest(model=model), self.assertRaises(AccessError):
                self.env[model].with_user(internal).check_access("read")
