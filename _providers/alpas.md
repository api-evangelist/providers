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
    rate_limit_signal: documented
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
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/alpas/hosts/alpas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alpas-hosts.yml
- group: other
  href: https://artifacts.apis.io/alpas/vendors/alpas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alpas-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alpas/security/alpas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alpas.ai/
- group: start
  title: ''
  type: Login
  url: https://app.alpas.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://alpas.ai/news/
- group: operate
  title: ''
  type: Contact
  url: https://alpas.ai/contact/
- group: company
  title: ''
  type: About
  url: https://alpas.ai/company/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alpas.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alpas.ai/privacy/
- group: other
  title: ''
  type: Imprint
  url: https://alpas.ai/imprint/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alpas-ai/
created: '2026-12-09'
description: Alpas (operated by Alpas GmbH, Berlin, Germany; founded in 2020 and backed by Y Combinator) builds an AI platform for strategic sourcing and supplier search aimed at industrial companies. The platform takes procurement teams from spend data to category strategy, and from strategy to qualified suppliers with comparable offers. Alpas is named in the Gartner Market Guide for Sourcing Applications. No public API, developer portal or API documentation is published on alpas.ai; the web application is reached at app.alpas.ai.
image: https://alpas.ai/apple-touch-icon.png
layout: provider
modified: '2026-12-09'
name: Alpas
nav: Providers
network: true
overview: Alpas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Strategic Sourcing, Supplier Search, and Artificial Intelligence.
plans:
- name: Alpas Plans Pricing
  plan_count: 0
  slug: alpas-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Alpas Rate Limits
  slug: alpas-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alpas Domain Security
  slug: alpas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alpas
tags:
- Company
- Procurement
- Strategic Sourcing
- Supplier Search
- Artificial Intelligence
- Supply Chain
- Spend Analysis
website: https://alpas.ai/
---
