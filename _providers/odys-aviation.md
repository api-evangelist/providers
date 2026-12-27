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
  href: https://artifacts.apis.io/odys-aviation/hosts/odys-aviation-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/odys-aviation-hosts.yml
- group: other
  href: https://artifacts.apis.io/odys-aviation/vendors/odys-aviation-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/odys-aviation-vendors.yml
- group: auth
  href: https://artifacts.apis.io/odys-aviation/security/odys-aviation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odys-aviation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.odysaviation.com/
- group: company
  title: ''
  type: About
  url: https://www.odysaviation.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.odysaviation.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.odysaviation.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.odysaviation.com/contact
- group: company
  title: ''
  type: Partners
  url: https://www.odysaviation.com/partners
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.odysaviation.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.odysaviation.com/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.odysaviation.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Odys Aviation is a hybrid-electric power-system and VTOL drone manufacturer whose Next.js marketing site (sitemap lists only product, news, careers and legal pages) has no developer, API or docs section; /api, /developers and /docs return 404 and api.odysaviation.com does not resolve.
  evidence:
  - status: 200
    url: https://www.odysaviation.com/sitemap.xml
  - status: 404
    url: https://www.odysaviation.com/developers
  - status: 404
    url: https://www.odysaviation.com/docs
  - status: 404
    url: https://www.odysaviation.com/api
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Odys Aviation (Odys) develops hybrid-electric power systems that scale from 20 kW to 4 MW, validated in aviation and applied to UAVs, regional aircraft and ground applications. Its aircraft include Laila, a hybrid-electric tactical VTOL cargo drone, and Alta, a regional VTOL cargo aircraft, serving defense, counter-UAS and cargo logistics markets. Backed by Y Combinator. The company publishes no public developer program or API.
image: https://www.odysaviation.com/logo_icon1.png
layout: provider
modified: '2026-12-23'
name: Odys Aviation
nav: Providers
network: true
overview: Odys Aviation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hybrid Power, UAV, VTOL, Cargo, and Defense.
random_paper: 31
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 13.2
      score: 12.2
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.25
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Odys Aviation Domain Security
  slug: odys-aviation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: odys-aviation
tags:
- Hybrid Power
- UAV
- VTOL
- Cargo
- Defense
- Civil Aviation
- Humanitarian
website: https://www.odysaviation.com/
---
