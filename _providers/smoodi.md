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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/smoodi/llms/smoodi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smoodi-llms.txt
- group: agent
  href: https://artifacts.apis.io/smoodi/well-known/smoodi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smoodi-well-known.yml
- group: other
  href: https://artifacts.apis.io/smoodi/hosts/smoodi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smoodi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/smoodi/security/smoodi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smoodi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getsmoodi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getsmoodi.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getsmoodi.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.getsmoodi.com/faq
created: '2026-12-21'
description: Smoodi (smoodi, Inc.) makes fully automated, self-serve, self-cleaning smoothie machines for operators. The machines blend smoothies, protein shakes, milkshakes and hydration drinks from whole frozen fruit in under a minute, with no staff, blenders or cleanup. They are placed in universities, offices, hospitals, gyms, airports, grocery, retail and sports venues, and operators can take a monthly lease or a zero-capex program. Its website links to no public developer API or developer portal.
image: https://www.getsmoodi.com/Smoodi%20logo%202026%20Green.png
layout: provider
modified: '2026-12-24'
name: Smoodi
nav: Providers
network: true
overview: 'Smoodi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Service Equipment, Automation, Smoothies, and Vending.


  Smoodi''s developer surface includes engineering blog, support, and 6 more developer resources.'
plans:
- name: Smoodi Plans Pricing
  plan_count: 0
  slug: smoodi-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Smoodi Rate Limits
  slug: smoodi-rate-limits
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 8.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smoodi Domain Security
  slug: smoodi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smoodi
tags:
- Company
- Food Service Equipment
- Automation
- Smoothies
- Vending
- Healthy Food
- Hardware
website: https://www.getsmoodi.com/
---
