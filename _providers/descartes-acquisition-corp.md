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
- group: auth
  href: https://artifacts.apis.io/descartes-acquisition-corp/well-known/descartes-acquisition-corp-engage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/descartes-acquisition-corp-engage-security.txt
- group: agent
  href: https://artifacts.apis.io/descartes-acquisition-corp/well-known/descartes-acquisition-corp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/descartes-acquisition-corp-well-known.yml
- group: other
  href: https://artifacts.apis.io/descartes-acquisition-corp/hosts/descartes-acquisition-corp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/descartes-acquisition-corp-hosts.yml
- group: other
  href: https://artifacts.apis.io/descartes-acquisition-corp/vendors/descartes-acquisition-corp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/descartes-acquisition-corp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.descartes.com/legal/general-terms/terms-use-descartes-ideas-portals
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.descartes.com/privacy-center
- group: commercial
  title: ''
  type: Pricing
  url: http://www.descartes.com/resources/blog/pricing-guide-to-denied-party-screening-software-solutions
- group: company
  title: ''
  type: Newsroom
  url: https://www.descartes.com/media
- group: other
  title: ''
  type: Leadership
  url: https://www.descartes.com/who-we-are/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.descartes.com
- group: company
  title: ''
  type: Blog
  url: https://www.descartes.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.descartes.com/solutions/transportation-management/carrier-onboarding-fraud-prevention
- group: docs
  title: ''
  type: Documentation
  url: https://dev.descartes.com/
- group: auth
  href: https://artifacts.apis.io/descartes-acquisition-corp/security/descartes-acquisition-corp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/descartes-acquisition-corp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.descartes.com/
coverage:
  checked: '2026-11-30'
  detail: Developer portal at https://dev.descartes.com returns HTML without machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://dev.descartes.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Descartes Acquisition Corp. is a special purpose acquisition company (SPAC) focused on merging with logistics technology and supply chain firms. Founded in 2008 and headquartered in Waterloo, Ontario, it leverages expertise and network to accelerate growth of target companies and create shareholder value. The company is listed on Nasdaq Private Market, offering private investors opportunities to buy and sell its shares.
image: https://www.descartes.com/sites/default/files/media/images/2023-09/dsg-share-logo-2.jpg
layout: provider
modified: '2026-11-30'
name: Descartes Acquisition Corp.
nav: Providers
network: true
overview: 'Descartes Acquisition Corp. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EDI, Freight Forwarding, Customs Compliance, Transportation Management, and Ecommerce Software.


  Descartes Acquisition Corp.''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 51.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Descartes Acquisition Corp. Domain Security
  slug: descartes-acquisition-corp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: descartes-acquisition-corp
tags:
- EDI
- Freight Forwarding
- Customs Compliance
- Transportation Management
- Ecommerce Software
- Trade Intelligence
- Fleet Management
- Supply Chain Visibility
website: https://www.descartes.com/
---
