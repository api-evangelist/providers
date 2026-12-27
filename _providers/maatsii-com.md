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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides chart image endpoints and MCP integration.
  name: Maatsii API
  slug: maatsii-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://maatsii.com/trust
- group: other
  href: https://artifacts.apis.io/maatsii-com/hosts/maatsii-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maatsii-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/maatsii-com/vendors/maatsii-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maatsii-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maatsii.com/privacy
- group: auth
  href: https://artifacts.apis.io/maatsii-com/security/maatsii-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/maatsii-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/maatsii-com/security/maatsii-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maatsii-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maatsii.com/
created: '2026-11-17'
description: Maatsii provides a vision‑first technical analysis system that delivers market data as annotated chart images readable directly by AI models. The platform streams live charts—up to 200 frames refreshed every three seconds—without requiring API keys or rate limits. Users can access chart images via simple URLs, and the service includes an MCP endpoint for integration with Claude, ChatGPT, and other AI tools. Maatsii aims to render markets faster than models can read them, offering a connector for developers and agents to incorporate real‑time market visualizations into their workflows.
image: https://maatsii.com/opengraph-image.png?78c6d0ef9cbe3753
layout: provider
modified: '2026-11-17'
name: Maatsii
nav: Providers
network: true
overview: Maatsii is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Market Data, Charts, and Real-Time.
random_paper: 28
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 20.6
      score: 9.3
      weight: 0.15
    base: 9.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maatsii-com/maatsii-com-2026-12-08T225649.png
security:
- kind: domain-security
  name: Maatsii Domain Security
  slug: maatsii-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Maatsii Trust Center
  slug: maatsii-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: maatsii-com
tags:
- Company
- Artificial Intelligence
- Market Data
- Charts
- Real-Time
website: https://maatsii.com/
---
