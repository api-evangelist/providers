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
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Great Expectations, providing endpoints for data validation and documentation generation.
  name: Great Expectations API
  slug: great-expectations-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/great-expectations/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/great-expectations/llms/great-expectations-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/great-expectations-llms.txt
- group: other
  href: https://artifacts.apis.io/great-expectations/hosts/great-expectations-hosts.yml
  title: ''
  type: Hosts
  url: hosts/great-expectations-hosts.yml
- group: other
  href: https://artifacts.apis.io/great-expectations/vendors/great-expectations-vendors.yml
  title: ''
  type: Vendors
  url: vendors/great-expectations-vendors.yml
- group: build
  href: https://artifacts.apis.io/great-expectations/packages/great-expectations-packages.yml
  title: ''
  type: SDKs
  url: packages/great-expectations-packages.yml
- group: build
  href: https://artifacts.apis.io/great-expectations/packages/great-expectations-packages.yml
  title: ''
  type: Packages
  url: packages/great-expectations-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greatexpectations.io/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://www.greatexpectations.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greatexpectations.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.greatexpectations.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://greatexpectations.io/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.greatexpectations.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.greatexpectations.io/docs/0.18/oss/tutorials/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.greatexpectations.io/
- group: auth
  href: https://artifacts.apis.io/great-expectations/security/great-expectations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/great-expectations-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greatexpectations.io
coverage:
  checked: '2026-12-03'
  detail: Documentation pages are rendered with JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.greatexpectations.io/docs/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Great Expectations is an open-source data validation, documentation, and profiling framework that helps teams maintain data quality and confidence. It provides a flexible, extensible platform for defining expectations, generating data docs, and integrating with modern data stacks such as Snowflake, Databricks, and Airflow. The project supports a vibrant community, offering extensive guides, tutorials, and integrations for various data sources and orchestration tools. Great Expectations aims to make data pipelines more reliable by catching anomalies early and providing clear, actionable insights for data engineers and analysts.
image: https://images.ctfassets.net/ycwst8v1r2x5/1E8joF6yPfJwQr0XeEgAjx/37de76b6aa3e67affa9e23a4c815b54a/GE-Preview.png
layout: provider
modified: '2026-12-02'
name: Great Expectations
nav: Providers
network: true
overview: 'Great Expectations is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Quality, Open Source, Python, Data Engineering, and Validation.


  Great Expectations'' developer surface includes pricing, engineering blog, API reference, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 21.6
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/great-expectations/great-expectations-2026-12-08T213201.png
security:
- kind: domain-security
  name: Great Expectations Domain Security
  slug: great-expectations-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: great-expectations
tags:
- Data Quality
- Open Source
- Python
- Data Engineering
- Validation
website: https://greatexpectations.io
---
