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
- group: commercial
  href: https://artifacts.apis.io/droneclearthailand-com/plans/droneclearthailand-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/droneclearthailand-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/droneclearthailand-com/llms/droneclearthailand-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/droneclearthailand-com-llms.txt
- group: other
  href: https://artifacts.apis.io/droneclearthailand-com/hosts/droneclearthailand-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/droneclearthailand-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.droneclearthailand.com/legal-notice
- group: start
  title: ''
  type: SignUp
  url: https://www.droneclearthailand.com/register-drone-before-arrival-thailand
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.droneclearthailand.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.droneclearthailand.com/category/pricing
- group: auth
  href: https://artifacts.apis.io/droneclearthailand-com/security/droneclearthailand-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/droneclearthailand-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://droneclearthailand.com/
coverage:
  checked: '2026-11-06'
  detail: The company offers drone registration services and has no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.droneclearthailand.com/
  reason: not-a-software-company
  state: none
created: '2026-11-05'
description: DroneClear Thailand provides full-service drone registration and compliance in Thailand, handling CAAT and NBTC registration, pilot exam preparation, and liability insurance for visitors. Based in Hua Hin, they offer transparent pricing, detailed guides, and support to ensure safe drone operations under Thai regulations.
image: https://www.droneclearthailand.com/assets/img/og-default.jpg
layout: provider
modified: '2026-11-05'
name: DroneClear Thailand
nav: Providers
network: true
overview: 'DroneClear Thailand is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drone, Registration, Thailand, Compliance, and Services.


  DroneClear Thailand''s developer surface includes signup flow, pricing, and 7 more developer resources.'
plans:
- name: DroneClear Thailand Plans Pricing
  plan_count: 3
  slug: droneclearthailand-com-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 17.1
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DroneClear Thailand Domain Security
  slug: droneclearthailand-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: droneclearthailand-com
tags:
- Drone
- Registration
- Thailand
- Compliance
- Services
website: https://droneclearthailand.com/
---
