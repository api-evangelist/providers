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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Mako API as documented publicly: 48 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Mako API
  slug: mako-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mako-ai/plans/mako-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mako-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mako-ai/rules/mako-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mako-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mako-ai/vocabulary/mako-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mako-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mako-ai/conformance/mako-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mako-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mako-ai/well-known/mako-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mako-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/mako-ai/well-known/mako-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mako-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mako-ai/hosts/mako-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mako-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mako-ai/vendors/mako-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mako-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/mako-ai/packages/mako-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/mako-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/mako-ai/packages/mako-ai-packages.yml
  title: ''
  type: Packages
  url: packages/mako-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mako.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://mako.ai/support
- group: auth
  title: ''
  type: Security
  url: https://mako.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mako.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://mako.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mako.ai/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mako.ai/getting-started/
- group: auth
  href: https://artifacts.apis.io/mako-ai/security/mako-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mako-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mako-ai/security/mako-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mako-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mako.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mako.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://mako.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.mako.ai
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.mako.ai/api/mcp
  - status: 200
    url: https://mako.ai/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Mako is an open-source AI data platform offering ETL, dbt orchestration, a SQL client, dashboards, and an app builder. It features an AI agent that understands your schema, replacing multiple tools with a unified solution for data engineering and analytics.
layout: provider
modified: '2026-11-17'
name: Mako
nav: Providers
network: true
overview: 'Mako is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data, Open Source, ETL, and Platform.


  The Mako catalog on APIs.io includes 1 Spectral governance ruleset.


  Mako''s developer surface includes support, engineering blog, API reference, getting-started guide, documentation, pricing, and 17 more developer resources.'
plans:
- name: Mako Plans Pricing
  plan_count: 3
  slug: mako-ai-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Mako API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: mako-ai-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 31.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.8
    catalog_earned_first_party: 12.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 33.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mako-ai/mako-ai-2026-12-08T225849.png
security:
- kind: domain-security
  name: Mako Domain Security
  slug: mako-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mako Vulnerability Disclosure
  slug: mako-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mako-ai
tags:
- Artificial Intelligence
- Data
- Open Source
- ETL
- Platform
website: https://mako.ai/
---
