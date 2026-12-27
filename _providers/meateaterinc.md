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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/meateaterinc/llms/meateaterinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meateaterinc-llms.txt
- group: agent
  href: https://artifacts.apis.io/meateaterinc/well-known/meateaterinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meateaterinc-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.themeateater.com/about-us/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.themeateater.com/en-US
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.themeateater.com/about-us/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.themeateater.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.themeateater.com/
- group: other
  href: https://artifacts.apis.io/meateaterinc/hosts/meateaterinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meateaterinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/meateaterinc/vendors/meateaterinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/meateaterinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/meateaterinc/security/meateaterinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meateaterinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.themeateater.com/
coverage:
  checked: '2026-12-19'
  detail: GraphQL endpoint requires POST for introspection, which is disallowed, preventing contract retrieval.
  evidence:
  - status: 200
    url: https://store.themeateater.com/api/graphql
  reason: auth-required
  state: gated
created: '2026-12-15'
description: MeatEater is an outdoor lifestyle company that creates premium content and sells apparel, equipment, and accessories for hunters, anglers, and other outdoor enthusiasts. It offers articles, videos, podcasts, recipes, and a store with hunting gear, fishing gear, firearms accessories, and clothing.
image: https://www.themeateater.com/static/images/meateater-logo-white-1920x1080.jpg
layout: provider
modified: '2026-12-15'
name: Meateaterinc
nav: Providers
network: true
overview: 'Meateaterinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Outdoor Media, Hunting, Fishing, Apparel, and Gear.


  Meateaterinc''s developer surface includes support, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meateaterinc Domain Security
  slug: meateaterinc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: meateaterinc
tags:
- Outdoor Media
- Hunting
- Fishing
- Apparel
- Gear
- Conservation
website: https://www.themeateater.com/
---
