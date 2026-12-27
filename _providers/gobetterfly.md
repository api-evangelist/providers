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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Betterfly provides a benefits platform API documented on their website. No machine‑readable contract was found despite probing known locations.
  name: Betterfly API
  slug: betterfly-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gobetterfly/llms/gobetterfly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gobetterfly-llms.txt
- group: agent
  href: https://artifacts.apis.io/gobetterfly/well-known/gobetterfly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gobetterfly-well-known.yml
- group: other
  href: https://artifacts.apis.io/gobetterfly/hosts/gobetterfly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gobetterfly-hosts.yml
- group: other
  href: https://artifacts.apis.io/gobetterfly/vendors/gobetterfly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gobetterfly-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.betterfly.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://betterfly.com/en-us/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://betterfly.com/en-us/resources/blog/employee-benefit-plan/
- group: auth
  href: https://artifacts.apis.io/gobetterfly/security/gobetterfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gobetterfly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://betterfly.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered at any known endpoint.
  evidence:
  - status: 0
    url: https://api.betterfly.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Betterfly is a privately held AI‑powered benefits platform that combines health, wellness and financial incentives for employees. It helps employers improve health outcomes, reduce costs and increase engagement by offering a unified benefits experience, data‑driven insights and gamified rewards. The company, founded in 2018 and based in Miami, serves businesses worldwide with a focus on preventive health and employee wellbeing.
image: https://cdn.sanity.io/images/aim316fg/production/7d43399db18eaf4752313dd14ecba6b59d2a5c52-1200x630.png
layout: provider
modified: '2026-12-02'
name: Betterfly
nav: Providers
network: true
overview: 'Betterfly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Benefits, Prevention, Rewards, and Telehealth.


  Betterfly''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 12.1
      score: 13.9
      weight: 0.15
    base: 8.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Betterfly Domain Security
  slug: gobetterfly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gobetterfly
tags:
- Benefits
- Prevention
- Rewards
- Telehealth
website: https://betterfly.com
---
