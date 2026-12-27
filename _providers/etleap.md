---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Etleap's external REST API for creating and managing connections, pipelines, models, dbt schedules, teams, and users. Uses HTTP Basic authentication.
  name: Etleap API v2
  slug: etleap-api-v2
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.etleap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.etleap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.etleap.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.etleap.com/docs/api-v2
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.etleap.com/documentation/quickstarts/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/etleap
- group: company
  title: ''
  type: Blog
  url: https://etleap.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.etleap.com/#/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://etleap.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://etleap.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.etleap.com
- group: auth
  href: https://artifacts.apis.io/etleap/authentication/etleap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/etleap-authentication.yml
- group: build
  href: https://artifacts.apis.io/etleap/packages/etleap-packages.yml
  title: ''
  type: Packages
  url: packages/etleap-packages.yml
- group: build
  href: https://artifacts.apis.io/etleap/packages/etleap-packages.yml
  title: ''
  type: SDKs
  url: packages/etleap-packages.yml
- group: agent
  href: https://artifacts.apis.io/etleap/mcp/etleap-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/etleap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/etleap/llms/etleap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/etleap-llms.txt
- group: design
  href: https://artifacts.apis.io/etleap/conventions/etleap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/etleap-conventions.yml
- group: design
  href: https://artifacts.apis.io/etleap/lifecycle/etleap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/etleap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/etleap/conformance/etleap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/etleap-conformance.yml
- group: auth
  href: https://artifacts.apis.io/etleap/conformance/etleap-conformance.yml
  title: ''
  type: Compliance
  url: conformance/etleap-conformance.yml
- group: design
  href: https://artifacts.apis.io/etleap/data-model/etleap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/etleap-data-model.yml
- group: auth
  href: https://artifacts.apis.io/etleap/security/etleap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etleap-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/etleap/terms/etleap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/etleap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/etleap/privacy/etleap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/etleap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/etleap/eligibility/etleap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/etleap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/etleap/ai-preferences/etleap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/etleap-ai-preferences.yml
created: '2026-07-17'
description: 'Etleap is a managed ETL and data-integration platform that streamlines data ingestion, transformation, and observability so data teams can build cloud data warehouses and lakes with minimal engineering effort. Originally built as an "autopilot" for Amazon Redshift, S3, and AWS Glue, Etleap now centers on Apache Iceberg as a data foundation: it continuously ingests operational data from 50+ databases, SaaS applications, event streams, and files; shapes it with visual data wrangling and dbt Core in a single pipeline; and keeps destination tables healthy with automated maintenance. Destinations include Amazon Redshift, Snowflake, Databricks, Amazon S3, and Iceberg. Etleap exposes a REST API v2 for creating and managing connections, pipelines, models, teams, and users, and ships an official Terraform provider generated from that API.'
image: https://framerusercontent.com/images/4uqulfTuAM7iY7udMPgBO6bEqME.png
layout: provider
modified: '2026-07-19'
name: Etleap
nav: Providers
network: true
overview: 'Etleap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Integration, ETL, ELT, and Data Pipeline.


  Etleap''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 20 more developer resources.'
random_paper: 35
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 28.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 41.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 29.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/etleap/etleap-2026-07-25T213654.png
security:
- kind: authentication
  name: Etleap Authentication
  slug: etleap-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Etleap Domain Security
  slug: etleap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: etleap
tags:
- Company
- Data Integration
- ETL
- ELT
- Data Pipeline
- Data Warehouse
- Data Lake
- Apache Iceberg
- Analytics
website: https://www.etleap.com/
---
