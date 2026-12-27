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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/qube-holdings/well-known/qube-holdings-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qube-holdings-well-known.yml
- group: other
  href: https://artifacts.apis.io/qube-holdings/hosts/qube-holdings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qube-holdings-hosts.yml
- group: other
  href: https://artifacts.apis.io/qube-holdings/vendors/qube-holdings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qube-holdings-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://qube.com.au/
- group: auth
  href: https://artifacts.apis.io/qube-holdings/security/qube-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qube-holdings-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://portal.qube.com.au/
- group: start
  title: ''
  type: Login
  url: https://gateway.qube.com.au/
- group: company
  title: ''
  type: Newsroom
  url: https://qube.com.au/news/
- group: operate
  title: ''
  type: Support
  url: https://qube.com.au/contact/
- group: company
  title: ''
  type: Investors
  url: https://qube.com.au/investor/
- group: other
  title: ''
  type: Sustainability
  url: https://qube.com.au/sustainability/
- group: company
  title: ''
  type: Careers
  url: https://careers.qube.com.au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qube.com.au/about/standard-terms-for-provision-of-services/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qube.com.au/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qube-holdings/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/qubeholdings/
- group: other
  href: https://artifacts.apis.io/qube-holdings/privacy/qube-holdings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qube-holdings-privacy-policy.yml
created: '2026-10-22'
description: Qube Holdings is Australia's largest integrated provider of import and export logistics services, operating across Australia, New Zealand and South-East Asia with a workforce of around 10,000 employees. Its Operating Division comprises Qube Logistics and Qube Ports and Bulk, and it holds a 50 per cent interest in Patrick Terminals, Australia's leading container terminal operator. Formerly ASX-listed (Qube Holdings LTD), Qube is now a private company majority-owned by a Macquarie Asset Management-led consortium including UniSuper and Pontegadea. Customers interact through login-gated web portals (Services Portal, Gateway, Global Track & Trace); no public developer API documentation was found on its sites.
image: https://qube.com.au/wp-content/uploads/2024/02/logo-qube.svg
layout: provider
modified: '2026-10-22'
name: Qube Holdings
nav: Providers
network: true
overview: 'Qube Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Ports, Stevedoring, and Supply Chain.


  Qube Holdings'' developer surface includes support and 16 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qube-holdings/qube-holdings-2026-11-03T141830.png
security:
- kind: domain-security
  name: Qube Holdings Domain Security
  slug: qube-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qube-holdings
tags:
- Company
- Logistics
- Ports
- Stevedoring
- Supply Chain
- Freight
- Australia
- Transportation
website: https://qube.com.au/
---
