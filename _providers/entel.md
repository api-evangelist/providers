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
  href: https://artifacts.apis.io/entel/hosts/entel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entel-hosts.yml
- group: other
  href: https://artifacts.apis.io/entel/vendors/entel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entel-vendors.yml
- group: build
  href: https://artifacts.apis.io/entel/packages/entel-packages.yml
  title: ''
  type: SDKs
  url: packages/entel-packages.yml
- group: build
  href: https://artifacts.apis.io/entel/packages/entel-packages.yml
  title: ''
  type: Packages
  url: packages/entel-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.entel.cl/servicios-entretencion/terminos-y-condiciones-google-play
- group: company
  title: ''
  type: Blog
  url: https://www.entel.cl/blog/tips
- group: auth
  href: https://artifacts.apis.io/entel/security/entel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.entel.cl
coverage:
  checked: '2026-11-29'
  detail: The Entel website provides consumer services but no public developer portal or API documentation.
  evidence:
  - status: 200
    url: https://www.entel.cl
  reason: no-developer-program
  state: none
created: '2026-11-29'
description: Entel is a Chilean telecommunications company offering mobile phone services, home internet, fiber broadband, and corporate solutions. The website provides consumer and business offerings, support resources, and corporate information, reflecting its role as a major provider in the Chilean market.
image: https://entel.cdn.modyo.com/uploads/09508d7c-ad57-438f-aabc-c9afcee9253f/original/Img-og-Logo.jpg
layout: provider
modified: '2026-11-29'
name: Entel
nav: Providers
network: true
overview: 'Entel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Chile, Mobile, and Internet.


  Entel''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 20.4
      score: 6.0
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entel Domain Security
  slug: entel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: entel
tags:
- Company
- Telecommunications
- Chile
- Mobile
- Internet
website: https://www.entel.cl
---
