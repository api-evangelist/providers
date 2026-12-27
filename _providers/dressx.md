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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/dressx/hosts/dressx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dressx-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://dressx.com/news
- group: start
  title: ''
  type: Login
  url: https://api.dressx.com/login/?next=/
- group: auth
  href: https://artifacts.apis.io/dressx/security/dressx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dressx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dressx.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dressx.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dressx.com/policies/terms-of-service
- group: company
  title: ''
  type: Website
  url: https://dressx.com
coverage:
  checked: '2026-12-01'
  detail: No public API documentation or machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.dressx.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: DressX develops AI-powered virtual try‑on and e‑commerce solutions that help fashion brands improve the shopping experience. Their platform enables customers to see garments on themselves digitally, increasing conversion rates and reducing returns. DressX offers products such as AI‑Try‑On, AI‑Studio, and virtual fitting tools for retailers and brands, aiming to modernize online fashion shopping.
image: https://framerusercontent.com/assets/utWeHfuShjKj3PjSNww5bSwchk.jpg
layout: provider
modified: '2026-11-30'
name: DressX
nav: Providers
network: true
overview: DressX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fashion, E-Commerce, and Virtual Try-On.
random_paper: 25
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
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
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DressX Domain Security
  slug: dressx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dressx
tags:
- Company
- Artificial Intelligence
- Fashion
- E-Commerce
- Virtual Try-On
website: https://dressx.com
---
