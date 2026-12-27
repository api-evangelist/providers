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
  href: https://artifacts.apis.io/uzaje/hosts/uzaje-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uzaje-hosts.yml
- group: auth
  href: https://artifacts.apis.io/uzaje/security/uzaje-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uzaje-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uzaje.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/42113456/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC-89vSBa46_fCLBvXKkWsNw/videos
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/uzaje
coverage:
  checked: '2026-12-24'
  detail: Uzaje ceased operations on 26 May 2026 after receivership, and uzaje.com now serves only a cessation notice; the only machine-readable surface is the stock WordPress REST index at uzaje.com/wp-json/ (platform default, not a published API), and no OpenAPI, GraphQL, AsyncAPI, WSDL or developer documentation exists on uzaje.com or api.uzaje.com.
  evidence:
  - status: 200
    url: https://uzaje.com/
  - note: generic WordPress REST discovery document, not a provider-published contract
    status: 200
    url: https://uzaje.com/wp-json/
  - status: 301
    url: https://uzaje.com/graphql
  reason: defunct
  state: none
created: '2026-12-24'
description: Uzaje is a French social and solidarity economy company, founded in 2019 and based in Neuilly-sur-Marne, that provided industrial washing of reusable containers and packaging and change-management support to help commercial catering and food-industry businesses move to packaging reuse (in response to the EGAlim and AGEC laws and the EU PPWR). Its own site states that after receivership (redressement judiciaire, 31 March 2026) and no takeover offer at the Bobigny commercial court, Uzaje ceased operations on 26 May 2026 and closed all washing sites; inquiries go to its judicial liquidator. Uzaje has not published a public API or developer program.
image: https://uzaje.com/wp-content/uploads/2022/05/Logo-Uzaje.png
layout: provider
modified: '2026-12-24'
name: Uzaje
nav: Providers
network: true
overview: 'Uzaje is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Packaging Reuse, Circular Economy, Industrial Washing, and Food Service.


  Uzaje''s developer surface includes YouTube channel and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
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
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uzaje Domain Security
  slug: uzaje-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uzaje
tags:
- Company
- Packaging Reuse
- Circular Economy
- Industrial Washing
- Food Service
- Sustainability
- France
- Defunct
website: https://uzaje.com/
---
