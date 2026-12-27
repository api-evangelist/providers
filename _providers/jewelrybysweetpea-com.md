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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jewelrybysweetpea-com/security/jewelrybysweetpea-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jewelrybysweetpea-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jewelrybysweetpea-com/well-known/jewelrybysweetpea-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jewelrybysweetpea-com-security.txt
- group: agent
  href: https://artifacts.apis.io/jewelrybysweetpea-com/well-known/jewelrybysweetpea-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jewelrybysweetpea-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jewelrybysweetpea-com/hosts/jewelrybysweetpea-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jewelrybysweetpea-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jewelrybysweetpea-com/vendors/jewelrybysweetpea-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jewelrybysweetpea-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jewelrybysweetpea.com/Terms-and-Conditions_ep_2-1.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jewelrybysweetpea.com/privacy-policy.html
- group: start
  title: ''
  type: Login
  url: https://jewelrybysweetpea.com/web/login
- group: company
  title: ''
  type: Blog
  url: https://jewelrybysweetpea.com/blog
- group: auth
  href: https://artifacts.apis.io/jewelrybysweetpea-com/security/jewelrybysweetpea-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jewelrybysweetpea-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jewelrybysweetpea-com/security/jewelrybysweetpea-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jewelrybysweetpea-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jewelrybysweetpea.com/
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or machine-readable contract was found on the provider's site.
  evidence:
  - status: 0
    url: https://api.jewelrybysweetpea.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-12'
description: Jewelry by Sweet Pea is a family‑owned fine jewelry retailer founded in 2008, offering a wide range of rings, necklaces, earrings, bracelets and licensed team jewelry. The company emphasizes free shipping, free gift boxes, and authentic licensed designs, with a focus on quality precious metals and gemstones. Based in Barnwell, South Carolina, it serves customers online with a commitment to personalized service and a variety of collections including 14k gold, sterling silver, and custom pieces.
image: https://images.jewelrybysweetpea.com/site/home/collection-wi-w800.jpg
layout: provider
modified: '2026-11-12'
name: Jewelry by Sweet Pea
nav: Providers
network: true
overview: 'Jewelry by Sweet Pea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Jewelry, E-Commerce, Retail, Fine Jewelry, and Family Owned.


  Jewelry by Sweet Pea''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 13.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.97
  coverage:
    artifact_dirs: 10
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
    discoverability: 58.9
    operational_transparency: 9.5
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
  previous_composite: 14.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/jewelrybysweetpea-com/jewelrybysweetpea-com-2026-12-08T221730.png
security:
- kind: domain-security
  name: Jewelry by Sweet Pea Domain Security
  slug: jewelrybysweetpea-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jewelry by Sweet Pea Vulnerability Disclosure
  slug: jewelrybysweetpea-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jewelrybysweetpea-com
tags:
- Jewelry
- E-Commerce
- Retail
- Fine Jewelry
- Family Owned
website: https://jewelrybysweetpea.com/
---
