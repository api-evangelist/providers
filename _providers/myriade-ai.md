---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Myriade AI platform providing data governance and MCP connector.
  name: Myriade API
  slug: myriade-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/myriade-ai/plans/myriade-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myriade-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.myriade.ai/security
- group: agent
  href: https://artifacts.apis.io/myriade-ai/well-known/myriade-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myriade-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/myriade-ai/hosts/myriade-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myriade-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/myriade-ai/vendors/myriade-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myriade-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/myriade-ai/security/myriade-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/myriade-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/myriade-ai/security/myriade-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myriade-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myriade.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.myriade.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://app.myriade.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myriade.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myriade.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myriade.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.myriade.ai/security
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are HTML with no machine‑readable OpenAPI/GraphQL spec discovered.
  evidence:
  - status: 200
    url: https://www.myriade.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Myriade provides an AI‑powered data governance platform that helps enterprises document, define, and enforce access rules for their data. It offers a customizable MCP (Model Context Protocol) connector for popular AI assistants, a catalog that auto‑documents data sources, and tools for data teams to manage privacy, security, and compliance. Founded four years ago, Myriade serves businesses across retail, finance, and logistics, delivering a free trial and tiered plans for teams of all sizes.
image: https://www.myriade.ai/og-image.png
layout: provider
modified: '2026-11-18'
name: Myriade
nav: Providers
network: true
overview: 'Myriade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Governance, Enterprise, Software-as-a-Service, and Platform.


  Myriade''s developer surface includes documentation, getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: Myriade Plans Pricing
  plan_count: 3
  slug: myriade-ai-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 23.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Myriade Domain Security
  slug: myriade-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Myriade Trust Center
  slug: myriade-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: myriade-ai
tags:
- Artificial Intelligence
- Data Governance
- Enterprise
- Software-as-a-Service
- Platform
website: https://myriade.ai/
---
