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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/mercato/well-known/mercato-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mercato-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://mercato.com/security
- group: auth
  href: https://artifacts.apis.io/mercato/well-known/mercato-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mercato-security.txt
- group: agent
  href: https://artifacts.apis.io/mercato/well-known/mercato-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mercato-well-known.yml
- group: other
  href: https://artifacts.apis.io/mercato/hosts/mercato-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mercato-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mercato/security/mercato-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mercato-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mercato/security/mercato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercato-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mercato.com/
coverage:
  checked: '2026-12-16'
  detail: No public API documentation or machine-readable contract was found on Mercato's site.
  evidence:
  - status: 0
    url: https://api.mercato.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Mercato is a grocery delivery and nutrition benefits platform that connects consumers with local supermarkets and specialty stores. It offers a curated selection of fresh produce, pantry staples, and household items, delivering them directly to customers’ doors. The service emphasizes convenience, quality, and personalized recommendations, aiming to simplify the shopping experience while supporting local retailers.
image: https://www.mercato.com/logo.png
layout: provider
modified: '2026-12-15'
name: Mercato
nav: Providers
network: true
overview: Mercato is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Delivery, Nutrition, and E-Commerce.
random_paper: 27
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 7.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.16
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mercato Domain Security
  slug: mercato-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mercato Vulnerability Disclosure
  slug: mercato-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mercato
tags:
- Company
- Grocery
- Delivery
- Nutrition
- E-Commerce
- Marketplace
website: https://www.mercato.com/
---
