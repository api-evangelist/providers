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
- group: agent
  href: https://artifacts.apis.io/thenightsky-com/llms/thenightsky-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thenightsky-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/thenightsky-com/well-known/thenightsky-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thenightsky-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/thenightsky-com/well-known/thenightsky-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thenightsky-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thenightsky-com/hosts/thenightsky-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thenightsky-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thenightsky-com/vendors/thenightsky-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thenightsky-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.thenightsky.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.thenightsky.com/
- group: auth
  href: https://artifacts.apis.io/thenightsky-com/security/thenightsky-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thenightsky-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thenightsky.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.thenightsky.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.thenightsky.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thenightsky.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thenightsky.com/legal/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.thenightsky.com/contact
coverage:
  checked: '2026-11-26'
  detail: Help center pages are static articles with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://help.thenightsky.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: The Night Sky creates custom star map prints and jewelry that capture the exact alignment of the night sky at any moment. Founded in Dublin in 2017, the company transforms personal memories into heirloom-quality products shipped worldwide, featured in major media and committed to quality, care, and conscience.
image: https://img.thenightsky.com/web-assets/marketing/smj9hxcWay1CTVczGRZ1ZWUTw.jpg
layout: provider
modified: '2026-11-26'
name: The Night Sky
nav: Providers
network: true
overview: 'The Night Sky is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Custom Products, Star Maps, Jewelry, and Irish.


  The Night Sky''s developer surface includes support, documentation, engineering blog, and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance: null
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
  name: The Night Sky Domain Security
  slug: thenightsky-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thenightsky-com
tags:
- E-Commerce
- Custom Products
- Star Maps
- Jewelry
- Irish
website: https://thenightsky.com/
---
