import yaml
import sys

with open('sellbird.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Update product section
config['product']['description'] = "ClearLeaff is an AI-first data engineering company specializing in high-performance systems, autonomous AI multi-agent systems, real-time data engineering (Kafka/Flink), and edge AI. We build in Rust and Go to deliver sub-10ms latencies and slash cloud bills."
config['product']['pricing'] = "Consultative pricing starting with a Technical Discovery Sprint"
config['product']['key_benefits'] = [
    "Production AI, Not Demos: End-to-end engineering with robust guardrails, evals, and SOC 2 readiness.",
    "Extreme Performance: Sub-10ms latencies and high-throughput streaming (1M+ events/sec) engineered in Rust and Go.",
    "Aggressive Cloud Spend Reduction: Slash compute spend by up to 72% via multi-cloud workload portability and Rust engines."
]

config['product']['offer']['primary'] = "Enterprise AI deployment and high-performance system modernization"
config['product']['offer']['entry'] = "1-2 week Technical Discovery Sprint to analyze bottlenecks and build an architecture blueprint"

# Update ICP section
config['icp']['industries'] = [
    "Financial Services & FinTech",
    "Logistics & Supply Chain",
    "Retail & E-Commerce",
    "Healthcare & Insurance",
    "Smart Manufacturing",
    "Enterprise SaaS"
]
config['icp']['company_size'] = "200-5000+ employees"
config['icp']['titles'] = [
    "Chief Technology Officer",
    "Chief AI Officer",
    "Chief Data Officer",
    "VP of Data Engineering",
    "VP of Cloud Architecture",
    "Head of Machine Learning"
]
config['icp']['hiring_signals'] = [
    "Machine Learning Engineer",
    "Data Engineer",
    "Rust Developer",
    "Go Developer",
    "AI Researcher"
]

class MyDumper(yaml.Dumper):
    def increase_indent(self, flow=False, indentless=False):
        return super(MyDumper, self).increase_indent(flow, False)

with open('sellbird.yaml', 'w') as f:
    yaml.dump(config, f, sort_keys=False, Dumper=MyDumper, default_flow_style=False, allow_unicode=True)

