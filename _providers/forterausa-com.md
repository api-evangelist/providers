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
- description: API documentation and developer resources for Fortera Global (formerly Forterausa)
  name: Fortera Global API
  slug: fortera-global-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/forterausa-com/hosts/forterausa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forterausa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/forterausa-com/vendors/forterausa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forterausa-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forteraglobal.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://forteraglobal.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://forteraglobal.com/leadership/
- group: auth
  href: https://artifacts.apis.io/forterausa-com/security/forterausa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forterausa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forteraglobal.com/
- group: other
  href: https://artifacts.apis.io/forterausa-com/privacy/forterausa-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forterausa-com-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite documentation host presence.
  evidence:
  - status: 0
    url: https://api.forterausa.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-25'
description: Forterausa, now operating as Fortera Global, develops low‑carbon cement technologies that reduce CO₂ emissions in construction. The company offers the ReAct product line and ReCarb plants, providing data, documentation, and carbon credit solutions to accelerate sustainable building practices worldwide. Backed by Khosla Ventures and other investors, Fortera aims to scale economical, low‑CO₂ cement production for global infrastructure projects.
layout: provider
modified: '2026-10-25'
name: Forterausa
nav: Providers
network: true
overview: Forterausa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Low-Carbon, Cement, Sustainability, and Technology.
random_paper: 8
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forterausa-com/forterausa-com-2026-11-03T132250.png
security:
- kind: domain-security
  name: Forterausa Domain Security
  slug: forterausa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forterausa-com
tags:
- Company
- Low-Carbon
- Cement
- Sustainability
- Technology
website: https://forteraglobal.com/
---
