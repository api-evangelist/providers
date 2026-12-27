---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The DolphinScheduler REST API enables programmatic management of projects, workflow definitions (DAGs), workflow instances, task types, schedules, resources, data sources, alerts, tenants, and users. '
  name: Apache DolphinScheduler REST API
  slug: apache-dolphinscheduler-rest-api
artifact_total: 40
common:
- group: commercial
  href: https://artifacts.apis.io/apache-dolphinscheduler/plans/apache-dolphinscheduler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-dolphinscheduler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-dolphinscheduler/rate-limits/apache-dolphinscheduler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-dolphinscheduler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-dolphinscheduler/finops/apache-dolphinscheduler-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-dolphinscheduler-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/dolphinscheduler/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/dolphinscheduler/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/dolphinscheduler/blob/dev/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/dolphinscheduler/blob/dev/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/dolphinscheduler/blob/dev/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-dolphinscheduler/security/apache-dolphinscheduler-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-dolphinscheduler-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-dolphinscheduler/security/apache-dolphinscheduler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-dolphinscheduler-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apache-dolphinscheduler
- group: start
  title: ''
  type: Portal
  url: https://dolphinscheduler.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://dolphinscheduler.apache.org/en-us/docs/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://dolphinscheduler.apache.org/en-us/docs/latest/user_doc/start/quick-start.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/dolphinscheduler
- group: build
  title: PyDolphinScheduler Python SDK
  type: SDKs
  url: https://github.com/apache/dolphinscheduler-sdk-python
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/apache-dolphinscheduler/refs/heads/main/vocabulary/apache-dolphinscheduler-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-dolphinscheduler/data-license/apache-dolphinscheduler-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-dolphinscheduler-data-license.yml
created: '2026-03-16'
description: Apache DolphinScheduler is a modern distributed and extensible data orchestration platform governed by the Apache Software Foundation. It provides a DAG-based visual workflow designer, multi-master/multi-worker architecture for horizontal scaling, and a comprehensive REST API for programmatic control. It supports dozens of task types (Shell, Spark, Flink, SQL, Python, HTTP, etc.), multi-cloud deployments, multi-tenancy, backfill, and a Python SDK (PyDolphinScheduler).
examples:
- key_count: 9
  name: Apache DolphinScheduler Schedule Example
  slug: apache-dolphinscheduler-schedule-example
- key_count: 12
  name: Apache DolphinScheduler Task Definition Example
  slug: apache-dolphinscheduler-task-definition-example
- key_count: 12
  name: Apache DolphinScheduler Workflow Definition Example
  slug: apache-dolphinscheduler-workflow-definition-example
- key_count: 10
  name: Apache DolphinScheduler Workflow Instance Example
  slug: apache-dolphinscheduler-workflow-instance-example
features:
- description: Web-based drag-and-drop interface for building directed acyclic graph (DAG) workflows with real-time execution visualization.
  name: DAG Visual Workflow Designer
- description: Comprehensive REST API for all platform operations including workflow management, scheduling, resource management, and administration.
  name: REST Open API
- description: Decentralized architecture with horizontal scaling support, capable of processing tens of millions of tasks per day.
  name: Multi-Master/Worker Architecture
- description: Built-in task types including Shell, Spark, Flink, SQL, Python, HTTP, DataX, Seatunnel, Jupyter, and custom task plugins.
  name: Rich Task Types
- description: Supports multiple tenants with isolated resource quotas, permissions, and workflow namespaces.
  name: Multi-Tenancy
- description: Version control for workflow definitions and instances, enabling rollback and auditing of workflow changes.
  name: Workflow Versioning
- description: Unified data source management supporting MySQL, PostgreSQL, Hive, Trino, Spark, ClickHouse, and many other databases.
  name: Data Source Management
- description: PyDolphinScheduler allows defining and managing workflows programmatically in Python with code-first workflow authoring.
  name: Python SDK
finops:
- has_sources: false
  method: generated
  name: Apache DolphinScheduler Finops
  primary_unit: request
  service_category: API
  slug: apache-dolphinscheduler-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-dolphinscheduler.png
integrations:
- description: Native Spark task type for submitting Spark batch and streaming jobs from DolphinScheduler workflows.
  name: Apache Spark
- description: Native Flink task type for submitting Flink stream processing jobs.
  name: Apache Flink
- description: Hive data source and task type for SQL-on-Hadoop workloads.
  name: Apache Hive
- description: Kubernetes deployment mode and K8s task type for container-native workflow execution.
  name: Kubernetes
- description: Official Docker images and Docker Compose configuration for rapid deployment.
  name: Docker
- description: Native task types for DataX and SeaTunnel data integration frameworks.
  name: DataX / SeaTunnel
- description: An Airflow provider package allows triggering DolphinScheduler workflows from Airflow DAGs.
  name: Apache Airflow
json_schemas:
- name: Schedule
  property_count: 9
  slug: apache-dolphinscheduler-schedule
- name: TaskDefinition
  property_count: 12
  slug: apache-dolphinscheduler-task-definition
- name: WorkflowDefinition
  property_count: 12
  slug: apache-dolphinscheduler-workflow-definition
- name: WorkflowInstance
  property_count: 10
  slug: apache-dolphinscheduler-workflow-instance
json_structures:
- name: Apache DolphinScheduler Schedule Structure
  property_count: 9
  slug: apache-dolphinscheduler-schedule-structure
- name: Apache DolphinScheduler Task Definition Structure
  property_count: 12
  slug: apache-dolphinscheduler-task-definition-structure
- name: Apache DolphinScheduler Workflow Definition Structure
  property_count: 12
  slug: apache-dolphinscheduler-workflow-definition-structure
- name: Apache DolphinScheduler Workflow Instance Structure
  property_count: 10
  slug: apache-dolphinscheduler-workflow-instance-structure
jsonld:
- class_count: 6
  name: Apache Dolphinscheduler Context
  property_count: 29
  slug: apache-dolphinscheduler-context
layout: provider
modified: '2026-04-19'
name: Apache DolphinScheduler
nav: Providers
network: true
overview: 'Apache DolphinScheduler is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, DAG, Data Pipeline, Open Source, and Orchestration.


  The Apache DolphinScheduler catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apache DolphinScheduler''s developer surface includes developer portal, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: Apache DolphinScheduler Plans Pricing
  plan_count: 3
  slug: apache-dolphinscheduler-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Apache DolphinScheduler Rate Limits
  slug: apache-dolphinscheduler-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache DolphinScheduler — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-dolphinscheduler-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 7.36
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.49
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 39.5
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 34.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-dolphinscheduler/apache-dolphinscheduler-2026-06-20T172053.png
security:
- kind: domain-security
  name: Apache DolphinScheduler Domain Security
  slug: apache-dolphinscheduler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache DolphinScheduler Vulnerability Disclosure
  slug: apache-dolphinscheduler-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-dolphinscheduler
tags:
- Apache
- DAG
- Data Pipeline
- Open Source
- Orchestration
- Python
- Scheduling
- Workflows
use_cases:
- description: Orchestrate complex ETL/ELT data pipelines with dependencies, retries, and monitoring across distributed systems.
  name: Data Pipeline Orchestration
- description: Schedule and manage ML model training, evaluation, and deployment pipelines with task dependencies.
  name: Machine Learning Workflows
- description: Orchestrate workflows spanning multiple cloud providers and data centers with unified scheduling.
  name: Multi-Cloud Data Workflows
- description: Schedule recurring SQL queries, reports, and analytics jobs against multiple data sources.
  name: SQL and Analytics Scheduling
- description: Automate deployment workflows, data quality checks, and operational tasks with DolphinScheduler DAGs.
  name: DevOps and CI/CD Pipelines
website: https://www.apache.org/
---
