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
- group: other
  href: https://artifacts.apis.io/westgate/hosts/westgate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/westgate-hosts.yml
- group: other
  href: https://artifacts.apis.io/westgate/vendors/westgate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/westgate-vendors.yml
- group: auth
  href: https://artifacts.apis.io/westgate/security/westgate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westgate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://westgatesupply.com/
- group: company
  title: ''
  type: Blog
  url: https://westgatesupply.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://westgatesupply.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://westgatesupply.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://westgatesupply.com/contact
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://westgatesupply.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://westgatesupply.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Westgate Supply is an industrial pipe, flange and fastener distributor that takes RFQs by email and web form; its Next.js site has no docs, developer or API pages (/api, /docs, /developers all 404), robots.txt disallows its internal /api/ and /portal/ routes, and api.westgatesupply.com does not resolve.
  evidence:
  - status: 200
    url: https://westgatesupply.com/
  - status: 404
    url: https://westgatesupply.com/api
  - status: 404
    url: https://westgatesupply.com/docs
  - status: 404
    url: https://westgatesupply.com/developers
  - status: 200
    url: https://westgatesupply.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Westgate Supply (Westgate Supply LLC) is a San Francisco-based industrial supply distributor backed by Y Combinator that quotes and ships pipe, tube and fittings, flanges, plate and structural steel, studs, bolts, nuts, gaskets, expansion joints, aluminum plate and bar, and custom-machined hardware to US industrial buyers. Customers send an RFQ by email or web form and receive pricing and lead times, with mill test reports on every order. It publishes no public developer API; its machine-readable surface is a website, a line-card PDF and a customer login portal.
image: https://westgatesupply.com/images/social/open-graph.png
layout: provider
modified: '2026-12-24'
name: Westgate Supply
nav: Providers
network: true
overview: 'Westgate Supply is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial Supply, Distribution, Manufacturing, and Procurement.


  Westgate Supply''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Westgate Supply Domain Security
  slug: westgate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: westgate
tags:
- Company
- Industrial Supply
- Distribution
- Manufacturing
- Procurement
- Steel
- Fasteners
- B2B
website: https://westgatesupply.com/
---
