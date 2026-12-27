---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    openapi_examples: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: whylogs is an open-source data logging library that creates approximate statistical profiles of datasets, enabling drift detection, data quality monitoring, and bias analysis for ML pipelines. Support
  name: whylogs
  slug: whylogs
- description: LangKit is an open-source toolkit that extracts telemetry from LLM prompts and responses including relevance, sentiment, toxicity, prompt injection signals, jailbreak similarity, refusal patterns, and
  name: LangKit
  slug: langkit
- description: 'WhyLabs Observability is the historical commercial SaaS that ingested whylogs profiles and LangKit telemetry for dashboards, drift alerts, and constraint monitoring. WhyLabs, Inc. has announced it is '
  name: WhyLabs Observability Platform
  slug: whylabs-observability
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/whylabs/hosts/whylabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/whylabs-hosts.yml
- group: build
  href: https://artifacts.apis.io/whylabs/integrations/whylabs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/whylabs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/whylabs/vendors/whylabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/whylabs-vendors.yml
- group: build
  href: https://artifacts.apis.io/whylabs/packages/whylabs-packages.yml
  title: ''
  type: Packages
  url: packages/whylabs-packages.yml
- group: commercial
  href: https://artifacts.apis.io/whylabs/plans/whylabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whylabs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whylabs/rate-limits/whylabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whylabs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whylabs/finops/whylabs-finops.yml
  title: ''
  type: FinOps
  url: finops/whylabs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://whylabs.ai/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/whylabs/whylogs/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/whylabs/whylogs/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/whylabs/whylogs/blob/mainline/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/whylabs/whylogs/blob/mainline/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/whylabs/whylogs/blob/mainline/LICENSE
- group: auth
  href: https://artifacts.apis.io/whylabs/security/whylabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whylabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whylabs.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whylabs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/whylabs/whylogs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/whylabs/langkit
- group: docs
  title: ''
  type: WhylogsDocumentation
  url: https://whylogs.readthedocs.io/
- group: operate
  title: ''
  type: CompanyStatus
  url: https://whylabs.ai/
- group: commercial
  href: https://artifacts.apis.io/whylabs/data-license/whylabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whylabs-data-license.yml
created: '2026-05-23'
description: WhyLabs was an AI observability platform focused on data and model monitoring for both classical ML and LLM workloads. It built and maintained whylogs, an open-source data logging library that produces statistical profiles of tabular and unstructured data, and LangKit, an open-source toolkit for LLM telemetry covering relevance, toxicity, prompt injection signals, and quality metrics. WhyLabs, Inc. has announced it is discontinuing operations and has open-sourced its platform; the whylogs and LangKit projects remain available on GitHub for community use and research.
features:
- description: Privacy-preserving statistical profiles of tabular, text, image, and embedding data.
  name: whylogs Profiling
- description: Out-of-the-box metrics for relevance, toxicity, prompt injection signals, and refusal patterns.
  name: LangKit LLM Telemetry
- description: Compare profiles over time to detect data and concept drift.
  name: Drift Detection
- description: Constraint-based checks on schema, ranges, missingness, and distribution properties.
  name: Data Quality Monitoring
- description: Profile-driven analysis of model inputs and outputs across protected groups.
  name: Bias and Fairness Analysis
- description: Core libraries remain available under permissive licenses on GitHub.
  name: Open Source
finops:
- has_sources: false
  method: generated
  name: WhyLabs Finops
  primary_unit: ''
  service_category: API
  slug: whylabs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whylabs.png
integrations:
- description: Profile pandas DataFrames directly with whylogs.
  name: pandas
- description: Generate whylogs profiles from PySpark and Spark Scala jobs.
  name: Spark
- description: Profile Snowflake tables for drift and quality monitoring.
  name: Snowflake
- description: Read and write whylogs profiles to S3 for distributed pipelines.
  name: AWS S3
- description: Log whylogs profiles alongside MLflow runs and models.
  name: MLflow
- description: Apply LangKit metrics to Hugging Face model outputs.
  name: Hugging Face
layout: provider
modified: '2026-10-06'
name: WhyLabs
nav: Providers
network: true
overview: 'WhyLabs is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Observability, ML Monitoring, LLM Monitoring, Open Source, and whylogs.


  WhyLabs'' developer surface includes engineering blog and 20 more developer resources.'
plans:
- name: WhyLabs Plans Pricing
  plan_count: 1
  slug: whylabs-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: WhyLabs Rate Limits
  slug: whylabs-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  open_source:
    applies: true
    score: 0.0
  previous_composite: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whylabs/whylabs-2026-06-20T201448.png
security:
- kind: domain-security
  name: WhyLabs Domain Security
  slug: whylabs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: whylabs
tags:
- AI Observability
- ML Monitoring
- LLM Monitoring
- Open Source
- whylogs
- Lang Kit
- Discontinued
use_cases:
- description: Monitor training and inference datasets for schema drift and quality issues.
  name: ML Data Quality
- description: Instrument LLM applications with LangKit metrics to track safety and quality over time.
  name: LLM Telemetry
- description: Detect distribution shifts in features and predictions for production ML models.
  name: Model Drift Monitoring
- description: Share statistical profiles between teams and environments without exposing raw data.
  name: Privacy-Preserving Logging
website: https://whylabs.ai/
---
