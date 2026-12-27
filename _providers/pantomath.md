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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.pantomath.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pantomath.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pantomath.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pantomath.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.pantomath.com/get-a-demo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pantomath-Dev
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.pantomath.com/
- group: build
  href: https://artifacts.apis.io/pantomath/packages/pantomath-packages.yml
  title: ''
  type: Packages
  url: packages/pantomath-packages.yml
- group: build
  href: https://artifacts.apis.io/pantomath/packages/pantomath-packages.yml
  title: ''
  type: SDKs
  url: packages/pantomath-packages.yml
- group: auth
  href: https://artifacts.apis.io/pantomath/authentication/pantomath-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pantomath-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pantomath/security/pantomath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pantomath-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pantomath/terms/pantomath-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pantomath-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pantomath/privacy/pantomath-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pantomath-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pantomath/compliance/pantomath-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pantomath-compliance.yml
- group: other
  href: https://artifacts.apis.io/pantomath/eligibility/pantomath-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pantomath-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pantomath/data-license/pantomath-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pantomath-data-license.yml
created: '2026-07-17'
description: Pantomath is an AI-powered Data Operations Center that monitors, manages, and automatically resolves issues across an organization's entire data analytics ecosystem. The platform combines 24/7 automated data monitoring, cross-platform data lineage and impact analysis, AI-driven incident detection, and autonomous root-cause analysis and remediation to deliver full self-resolution of issues across the data stack. Pantomath integrates with 60+ platforms spanning data warehouses (Snowflake, Redshift, BigQuery, Databricks), orchestration (Airflow, dbt, Astronomer), integration (Fivetran, Informatica, Matillion), BI/reporting (Power BI, Tableau, Looker, Sigma), and notification channels (Slack, Teams, PagerDuty). It exposes a first-party API-key-authenticated ingestion API and a published JavaScript SDK for sending custom real-time job and dataset logs. Backed by General Catalyst (Series B, $30M) and Snowflake Ventures.
image: https://cdn.prod.website-files.com/62eb9994831f69b55dba91c3/6696bce927aee1c5c91cffd8_Pantomath_Observability_Logo.png
layout: provider
modified: '2026-07-20'
name: Pantomath
nav: Providers
network: true
overview: 'Pantomath is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Observability, Data Operations, Data Pipeline Monitoring, and Data Lineage.


  Pantomath''s developer surface includes engineering blog, signup flow, authentication, and 13 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 19.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.71
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pantomath/pantomath-2026-08-07T191339.png
security:
- kind: authentication
  name: Pantomath Authentication
  slug: pantomath-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pantomath Domain Security
  slug: pantomath-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pantomath
tags:
- Company
- Data Observability
- Data Operations
- Data Pipeline Monitoring
- Data Lineage
- Data Quality
- Data Reliability
- Analytics
website: https://www.pantomath.com/
---
