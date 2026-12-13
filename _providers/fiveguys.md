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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/fiveguys/hosts/fiveguys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fiveguys-hosts.yml
- group: other
  href: https://artifacts.apis.io/fiveguys/vendors/fiveguys-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fiveguys-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://order.fiveguys.com/account/signup
- group: company
  title: ''
  type: Newsroom
  url: https://www.fiveguys.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.fiveguys.com/news/blog/were-sorry/
- group: auth
  href: https://artifacts.apis.io/fiveguys/security/fiveguys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiveguys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fiveguys.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fiveguys.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fiveguys.com/terms-of-use-website/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.fiveguys.com
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Five Guys is an American fast‑casual restaurant chain founded in 1986 in Arlington, Virginia. Known for its hand‑formed burgers, fresh‑cut fries, and a simple menu, the brand has expanded globally with over 1,700 locations. The company emphasizes quality ingredients, a no‑frills dining experience, and a commitment to community involvement, offering franchise opportunities and a focus on customer service.
image: https://www.fiveguys.com/wp-content/uploads/2025/07/home-hero.jpg
layout: provider
modified: '2026-12-02'
name: Fiveguys
nav: Providers
network: true
overview: 'Fiveguys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fast Food, Restaurant, Burgers, and Fries.


  Fiveguys'' developer surface includes signup flow, engineering blog, and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fiveguys Domain Security
  slug: fiveguys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fiveguys
tags:
- Company
- Fast Food
- Restaurant
- Burgers
- Fries
- Franchise
website: https://www.fiveguys.com
---
