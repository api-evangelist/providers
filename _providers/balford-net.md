---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  title: ''
  type: Security
  url: https://balford.net/privacy-statement/
- group: agent
  href: https://artifacts.apis.io/balford-net/llms/balford-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/balford-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/balford-net/well-known/balford-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/balford-net-security.txt
- group: agent
  href: https://artifacts.apis.io/balford-net/well-known/balford-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/balford-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/balford-net/hosts/balford-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/balford-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/balford-net/vendors/balford-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/balford-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://balford.net/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://balford.net/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://balford.net/news/
- group: other
  title: ''
  type: Leadership
  url: https://balford.net/team/
- group: auth
  href: https://artifacts.apis.io/balford-net/security/balford-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/balford-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/balford-net/security/balford-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/balford-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://balford.net/
- group: operate
  title: ''
  type: Support
  url: https://balford.net/support
- group: company
  title: ''
  type: Blog
  url: https://balford.net/blog
- group: commercial
  href: https://artifacts.apis.io/balford-net/terms/balford-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/balford-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/balford-net/privacy/balford-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/balford-net-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/balford-net/ai-preferences/balford-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/balford-net-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: Balford is a manufacturing company with no public developer API.
  evidence:
  - status: 403
    url: https://balford.net/
  reason: not-a-software-company
  state: none
created: '2026-11-02'
description: Balford is a China‑based manufacturer specializing in deep‑drawn metal housings and solenoid valve housings. The company offers metal stamping, CNC machining, progressive die stamping, sheet metal processing, and related engineering services. Its capabilities include precision metal stamping, CNC turning, milling, wire EDM, and PPAP‑ready production for robotics, UAVs, and industrial parts. Balford serves supplier networks and provides technical resources such as calculators, whitepapers, and engineering guides.
image: https://balford.net/media/2026/07/balford-metal-stamping-std.webp
layout: provider
modified: '2026-11-02'
name: Balford
nav: Providers
network: true
overview: 'Balford is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Metal Stamping, CNC Machining, Solenoid Housings, and China.


  Balford''s developer surface includes support, engineering blog, and 16 more developer resources.'
plans:
- name: Balford Plans Pricing
  plan_count: 0
  slug: balford-net-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Balford Rate Limits
  slug: balford-net-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.98
  coverage:
    artifact_dirs: 26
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
    developer_ergonomics: 7.0
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Balford Authentication
  slug: balford-net-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Balford Domain Security
  slug: balford-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Balford Vulnerability Disclosure
  slug: balford-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: balford-net
tags:
- Manufacturing
- Metal Stamping
- CNC Machining
- Solenoid Housings
- China
- Engineering
website: https://balford.net/
---
