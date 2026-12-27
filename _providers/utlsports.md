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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/utlsports/hosts/utlsports-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/utlsports-hosts.yml
- group: auth
  href: https://artifacts.apis.io/utlsports/security/utlsports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utlsports-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utlsports.com/
- group: company
  title: ''
  type: Blog
  url: https://utlsports.com/blog-all
- group: operate
  title: ''
  type: Support
  url: https://utlsports.com/contact
- group: company
  title: ''
  type: About
  url: https://utlsports.com/kamran-farid
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/utlsports
created: '2026-12-24'
description: UTLSports is the official platform of the Ultimate Thumb-Wrestling League (UTL), a competitive thumb-wrestling league founded by Kamran Farid that positions thumb combat as a global sport built on grip strength, strategy and discipline. Its site, utlsports.com, publishes league information, an about page for the founder, a blog, events and a contact form, with community channels on Discord, Medium, Instagram, LinkedIn and X. EquityZen lists UTLSports (founded 2017) on its secondary market for pre-IPO shares. No public API, developer portal or API documentation is published on the company's site.
image: https://utlsports.com/images/logo.png
layout: provider
modified: '2026-12-24'
name: UTLSports
nav: Providers
network: true
overview: 'UTLSports is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Sports League, Thumb Wrestling, and Entertainment.


  UTLSports'' developer surface includes engineering blog, support, and 5 more developer resources.'
plans:
- name: UTLSports Plans Pricing
  plan_count: 0
  slug: utlsports-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: UTLSports Rate Limits
  slug: utlsports-rate-limits
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UTLSports Domain Security
  slug: utlsports-domain-security
  summary_line: TLSv1.3 · DMARC
slug: utlsports
tags:
- Company
- Sports
- Sports League
- Thumb Wrestling
- Entertainment
- Private Company
website: https://utlsports.com/
---
