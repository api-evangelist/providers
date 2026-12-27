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
api_count: 1
apis:
- description: Channelcorp does not expose a public API.
  name: Channelcorp API
  slug: channelcorp-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/channelcorp/hosts/channelcorp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/channelcorp-hosts.yml
- group: other
  href: https://artifacts.apis.io/channelcorp/vendors/channelcorp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/channelcorp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/channelcorp/security/channelcorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/channelcorp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://channelcor.com
coverage:
  checked: '2026-10-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.channelcor.com/openapi.json
  - status: 404
    url: https://channelcor.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Channelcorp is a global leader in channel economics, partner finance, and channel growth consulting. Founded in 1989 and based in Vancouver, Canada, it provides strategic education, in‑house executive training, and public workshops across 29 countries, helping technology vendors and partners improve performance and revenue.
image: https://channelcor.com/wp-content/uploads/2026/03/cropped-LIUC-logos-1-1-150x150.png
layout: provider
modified: '2026-10-08'
name: Channelcorp
nav: Providers
network: true
overview: Channelcorp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Channel Economics, Partner Finance, and AI Tools.
random_paper: 5
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/channelcorp/channelcorp-2026-11-03T123838.png
security:
- kind: domain-security
  name: Channelcorp Domain Security
  slug: channelcorp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: channelcorp
tags:
- Company
- Consulting
- Channel Economics
- Partner Finance
- AI Tools
website: https://channelcor.com
---
