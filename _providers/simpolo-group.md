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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/simpolo-group/llms/simpolo-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simpolo-group-llms.txt
- group: other
  href: https://artifacts.apis.io/simpolo-group/hosts/simpolo-group-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simpolo-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/simpolo-group/vendors/simpolo-group-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simpolo-group-vendors.yml
- group: auth
  href: https://artifacts.apis.io/simpolo-group/security/simpolo-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpolo-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simpolo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.simpolo.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simpolo.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.simpolo.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.simpolo.com/about-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simpoloceramic/
coverage:
  checked: '2026-12-24'
  detail: Simpolo is an Indian tile and bathware manufacturer whose www.simpolo.com site and support.simpolo.com bathware support portal publish no API, developer docs or machine-readable contract, and no spec answered on www/support/api hosts of simpolo.com or simpolo.net.
  evidence:
  - status: 200
    url: https://www.simpolo.com/
  - status: 200
    url: https://support.simpolo.com/
  - status: 200
    url: https://www.simpolo.net
  reason: not-a-software-company
  state: none
created: '2026-12-21'
description: Simpolo Tiles & Bathware (legal entity Simpolo Vitrified Private Limited, registered office in Ahmedabad, Gujarat, India) is an Indian manufacturer of premium vitrified, ceramic, porcelain and marble-look tiles and bathware such as basins, EWCs, urinals and cisterns. Its website offers product collections, a digital visualizer, tiles calculator, technical guides, dealer enquiries and a bathware support portal. No public developer API is advertised on its site.
image: https://simpolo-web.s3.ap-south-1.amazonaws.com/uploads/media/seo/variance-preview--1-.jpg
layout: provider
modified: '2026-12-24'
name: Simpolo Tiles & Bathware
nav: Providers
network: true
overview: 'Simpolo Tiles & Bathware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Tiles, Ceramics, and Bathware.


  Simpolo Tiles & Bathware''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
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
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simpolo Tiles & Bathware Domain Security
  slug: simpolo-group-domain-security
  summary_line: TLSv1.3 · HSTS
slug: simpolo-group
tags:
- Company
- Manufacturing
- Tiles
- Ceramics
- Bathware
- Building Materials
- India
website: https://www.simpolo.com/
---
