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
    markdown_negotiation: true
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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference not publicly documented; no machine‑readable contract discovered.
  name: HireAHelper API
  slug: hireahelper-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hireahelper-com/llms/hireahelper-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hireahelper-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hireahelper-com/well-known/hireahelper-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hireahelper-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hireahelper-com/hosts/hireahelper-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hireahelper-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hireahelper-com/vendors/hireahelper-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hireahelper-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.hireahelper.com/help/faq/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hireahelper.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.hireahelper.com/sign-up/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hireahelper
- group: auth
  href: https://artifacts.apis.io/hireahelper-com/security/hireahelper-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hireahelper-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hireahelper.com/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found despite probing known hosts and documentation pages.
  evidence:
  - status: error
    url: https://api.hireahelper.com/openapi.json
  - status: 404
    url: https://www.hireahelper.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HireAHelper is an online platform that helps users compare and hire local moving companies by the hour. It offers services ranging from same‑day moves, long‑distance relocations, packing assistance, corporate and military relocations, and more. Users can browse movers by state, read reviews, and receive discounts such as the SAVE50LFS code. The site provides moving advice, detailed service listings, and a straightforward booking process for both residential and commercial moves.
image: https://images.contentstack.io/v3/assets/bltf3108d72654049b3/bltcf2fc27c3d6a1ef8/69baa64d7bdcda1018bbe433/mover-smiling-680.jpg?environment=production&width=1200&height=630&format=webp&quality=85
layout: provider
modified: '2026-11-11'
name: HireAHelper
nav: Providers
network: true
overview: 'HireAHelper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Moving, Services, Marketplace, Logistics, and Transportation.


  HireAHelper''s developer surface includes support, signup flow, and 8 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HireAHelper Domain Security
  slug: hireahelper-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hireahelper-com
tags:
- Moving
- Services
- Marketplace
- Logistics
- Transportation
- Company
website: https://hireahelper.com/
---
