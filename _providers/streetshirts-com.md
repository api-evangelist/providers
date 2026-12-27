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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documented on the help site, but no machine‑readable contract was found.
  name: Streetshirts API
  slug: streetshirts-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/streetshirts-com/llms/streetshirts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streetshirts-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/streetshirts-com/well-known/streetshirts-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streetshirts-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/streetshirts-com/hosts/streetshirts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/streetshirts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/streetshirts-com/vendors/streetshirts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/streetshirts-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.streetshirts.com/hc/en-gb
- group: company
  title: ''
  type: Newsroom
  url: https://streetshirts.com/blogs/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.streetshirts.com/
- group: auth
  href: https://artifacts.apis.io/streetshirts-com/security/streetshirts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streetshirts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streetshirts.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.streetshirts.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streetshirts.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streetshirts.com/policies/shipping-policy
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract could be retrieved despite public docs.
  evidence:
  - status: 200
    url: https://streetshirts.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Streetshirts Ltd is a UK‑based custom t‑shirt printing company offering on‑demand design and production. Customers can create their own designs using an online editor, choose from a wide range of apparel, and have items printed in‑house with eco‑friendly, waterless processes. The service promises fast dispatch, a satisfaction guarantee, and carbon‑neutral operations, serving both UK and EU markets.
image: http://streetshirts.com/cdn/shop/files/ss_icon_apple-white-2.png?v=1739013467
layout: provider
modified: '2026-11-25'
name: Streetshirts Ltd
nav: Providers
network: true
overview: 'Streetshirts Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Custom Apparel, Print on Demand, and United Kingdom.


  Streetshirts Ltd''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.7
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
  name: Streetshirts Ltd Domain Security
  slug: streetshirts-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: streetshirts-com
tags:
- Company
- E-Commerce
- Custom Apparel
- Print on Demand
- United Kingdom
website: https://streetshirts.com/
---
