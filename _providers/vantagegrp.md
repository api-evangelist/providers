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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/vantagegrp/hosts/vantagegrp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vantagegrp-hosts.yml
- group: other
  href: https://artifacts.apis.io/vantagegrp/vendors/vantagegrp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vantagegrp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vantagegrp.com/en/terms-and-conditions/
- group: auth
  href: https://artifacts.apis.io/vantagegrp/security/vantagegrp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vantagegrp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vantagegrp.com/en/
coverage:
  checked: '2026-12-15'
  detail: API host https://api.vantagegrp.com returns HTTP 520 for OpenAPI discovery endpoints, providing no machine‑readable contract.
  evidence:
  - status: 520
    url: https://api.vantagegrp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Vantage Specialty Chemicals, operating under the Vantagegrp brand, is a global supplier of naturally derived specialty ingredients and formulations. They serve consumer and industrial markets with solutions that emphasize sustainability, innovation, and customer‑first partnership. Their portfolio includes flavors, fragrances, functional ingredients, and custom blends designed to meet evolving market demands across food, beverage, personal care, and other sectors.
image: https://www.vantagegrp.com/wp-content/uploads/2026/03/cropped-faviconVantagePNG.png
layout: provider
modified: '2026-12-14'
name: Vantagegrp
nav: Providers
network: true
overview: Vantagegrp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chemicals, Specialty Ingredients, Consumer Goods, and Industrial Solutions.
random_paper: 31
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vantagegrp Domain Security
  slug: vantagegrp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vantagegrp
tags:
- Company
- Chemicals
- Specialty Ingredients
- Consumer Goods
- Industrial Solutions
website: https://www.vantagegrp.com/en/
---
