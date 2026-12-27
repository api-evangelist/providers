---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: half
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  title: IBM
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/databand-ai/dbnd/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/databand-ai/dbnd/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/databand-ai/dbnd/blob/develop/LICENSE
- group: company
  title: ''
  type: Website
  url: https://databand.ai/
- group: company
  title: ''
  type: Homepage
  url: https://www.ibm.com/products/watsonx-data-integration/data-observability
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/dobd
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ibm.com/docs/en/dobd
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dbnd.readme.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/databand-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/databand-ai/dbnd
- group: operate
  title: ''
  type: Support
  url: mailto:contact@databand.ai
- group: build
  href: https://artifacts.apis.io/databand/packages/databand-packages.yml
  title: ''
  type: Packages
  url: packages/databand-packages.yml
- group: build
  href: https://artifacts.apis.io/databand/packages/databand-packages.yml
  title: ''
  type: SDKs
  url: packages/databand-packages.yml
- group: build
  href: https://artifacts.apis.io/databand/cli/databand-cli.yml
  title: ''
  type: CLI
  url: cli/databand-cli.yml
- group: operate
  href: https://artifacts.apis.io/databand/changelog/databand-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/databand-changelog.yml
- group: auth
  href: https://artifacts.apis.io/databand/security/databand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databand-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/databand/llms/databand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databand-llms.txt
created: '2026-07-17'
description: DBND (Databand) is an open-source Python framework — a library, a set of APIs, and a CLI — for building, tracking, and observing data pipelines across data ingestion, preparation, ETL/ELT, and machine-learning workflows. It collects pipeline metadata (runs, metrics, dataframes, schemas) to give data-engineering teams a system of record for runs and to detect pipeline failures and data quality issues before they hit downstream consumers. The DBND SDK integrates with Apache Airflow, Apache Spark, Databricks, dbt, and IBM DataStage. Databand was acquired by IBM in 2022 and is now IBM Databand, part of IBM's data observability offering; the open-source DBND SDK remains published on PyPI and GitHub under the databand-ai organization.
image: https://avatars.githubusercontent.com/u/48434944
layout: provider
modified: '2026-07-18'
name: Databand
nav: Providers
network: true
overview: 'Databand is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Data Observability, Data Engineering, and Data Pipeline.


  Databand''s developer surface includes documentation, getting-started guide, support, CLI, changelog, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    - against: base
      contribution: 0.68
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 18.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/databand/databand-2026-07-25T211304.png
security:
- kind: domain-security
  name: Databand Domain Security
  slug: databand-domain-security
  summary_line: DMARC
slug: databand
tags:
- Company
- Enterprise
- Data Observability
- Data Engineering
- Data Pipeline
- Data Quality
- DataOps
- Machine Learning
- Open Source
- SDK
- CLI
- IBM
website: https://databand.ai/
---
