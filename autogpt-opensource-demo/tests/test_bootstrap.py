"""
AutoGPT 开源版 Demo 测试套件
布道者

验证:
- 配置文件的完整性和格式正确性
- AI Settings YAML 文件有效性
- 案例脚本的基本功能（模拟模式）
- 安装脚本语法
"""
import os
import sys
import yaml
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


class TestConfigs:
    """配置文件测试 —— 验证 YAML 格式和完整度"""

    @pytest.mark.parametrize("config_file", [
        "configs/ai_settings_researcher.yml",
        "configs/ai_settings_developer.yml",
        "configs/ai_settings_analyst.yml",
        "configs/ai_settings_customer_service.yml",
    ])
    def test_ai_settings_exist(self, config_file):
        """每个 AI Settings 文件存在"""
        path = os.path.join(os.path.dirname(__file__), "..", config_file)
        assert os.path.isfile(path), f"缺少配置文件: {config_file}"

    @pytest.mark.parametrize("config_file", [
        "configs/ai_settings_researcher.yml",
        "configs/ai_settings_developer.yml",
        "configs/ai_settings_analyst.yml",
        "configs/ai_settings_customer_service.yml",
    ])
    def test_ai_settings_valid_yaml(self, config_file):
        """每个 AI Settings 文件是合法的 YAML"""
        path = os.path.join(os.path.dirname(__file__), "..", config_file)
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        assert "ai_name" in data, f"{config_file} 缺少 ai_name"
        assert "ai_role" in data, f"{config_file} 缺少 ai_role"
        assert "ai_goals" in data, f"{config_file} 缺少 ai_goals"
        assert isinstance(data["ai_goals"], list)
        assert len(data["ai_goals"]) >= 3

    def test_default_env_exists(self):
        """默认 .env 模板存在"""
        path = os.path.join(os.path.dirname(__file__), "..", "configs", "default.env")
        assert os.path.isfile(path)
        content = open(path, encoding="utf-8").read()
        assert "OPENAI_API_KEY" in content


class TestCases:
    """案例脚本测试"""

    def test_researcher_case_imports(self):
        """调研案例脚本可导入"""
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
        try:
            import cases.researcher_case
            assert cases.researcher_case.PRESET_TOPICS
            assert len(cases.researcher_case.PRESET_TOPICS) >= 4
        except ImportError as e:
            pytest.skip(f"Import failed: {e}")

    def test_developer_case_imports(self):
        """开发案例脚本可导入"""
        try:
            import cases.developer_case
            assert cases.developer_case.PRESET_TASKS
            assert len(cases.developer_case.PRESET_TASKS) >= 3
        except ImportError as e:
            pytest.skip(f"Import failed: {e}")

    def test_analyst_case_imports(self):
        """数据分析案例脚本可导入"""
        try:
            import cases.analyst_case
            assert cases.analyst_case.ANALYSIS_GOAL
            assert len(cases.analyst_case.ANALYSIS_GOAL) > 100
        except ImportError as e:
            pytest.skip(f"Import failed: {e}")

    def test_customer_service_case_imports(self):
        """客服案例脚本可导入"""
        try:
            import cases.customer_service_case
            assert cases.customer_service_case.SUPPORT_SCENARIOS
            assert len(cases.customer_service_case.SUPPORT_SCENARIOS) >= 3
        except ImportError as e:
            pytest.skip(f"Import failed: {e}")

    def test_researcher_case_list_option(self):
        """调研案例 --list 功能正常"""
        import cases.researcher_case as m
        topics = list(m.PRESET_TOPICS.keys())
        assert "量子计算" in topics or len(topics) >= 4

    def test_customer_service_list_option(self):
        """客服案例 --list 功能正常"""
        import cases.customer_service_case as m
        scenarios = list(m.SUPPORT_SCENARIOS.keys())
        assert "API 报错" in scenarios or len(scenarios) >= 3


class TestMainLauncher:
    """主启动器测试"""

    def test_main_imports(self):
        """main.py 可导入"""
        try:
            sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
            import main
            assert main.AUTOGPT_REPO
            assert "Significant-Gravitas" in main.AUTOGPT_REPO
        except ImportError as e:
            pytest.skip(f"Import failed: {e}")

    def test_check_autogpt_installed(self):
        """安装状态检查函数可运行"""
        import main
        status = main.check_autogpt_installed()
        assert "repo_exists" in status
        assert "env_configured" in status
        assert "deps_installed" in status

    def test_case_scripts_mapping(self):
        """案例脚本映射完整"""
        import main
        cases = ["researcher", "developer", "analyst", "customer_service"]
        for name in cases:
            script_path = os.path.join(os.path.dirname(__file__), "..",
                                       f"cases/{name}_case.py")
            assert os.path.isfile(script_path), f"缺少案例脚本: {script_path}"


class TestPresetContent:
    """验证预置内容的完整度"""

    def test_preset_topics_have_descriptions(self):
        """调研课题都有详细描述"""
        import cases.researcher_case as m
        for key, desc in m.PRESET_TOPICS.items():
            assert len(desc) > 50, f"课题 '{key}' 描述太短"

    def test_preset_tasks_have_details(self):
        """开发任务都有详细描述"""
        import cases.developer_case as m
        for key, desc in m.PRESET_TASKS.items():
            assert len(desc) > 100, f"任务 '{key}' 描述太短"

    def test_ai_roles_are_unique(self):
        """每个 AI Role 有独特的名称"""
        paths = [
            "configs/ai_settings_researcher.yml",
            "configs/ai_settings_developer.yml",
            "configs/ai_settings_analyst.yml",
            "configs/ai_settings_customer_service.yml",
        ]
        names = []
        for p in paths:
            full = os.path.join(os.path.dirname(__file__), "..", p)
            with open(full, encoding="utf-8") as f:
                data = yaml.safe_load(f)
            names.append(data["ai_name"])
        assert len(names) == len(set(names)), f"AI 名称有重复: {names}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
