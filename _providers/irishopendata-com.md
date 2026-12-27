---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/irishopendata-com/vendors/irishopendata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/irishopendata-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/irishopendata-com/llms/irishopendata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/irishopendata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/irishopendata-com/well-known/irishopendata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/irishopendata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/irishopendata-com/hosts/irishopendata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/irishopendata-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/c-mongan/ireland-mcp/blob/main/PRIVACY.md
- group: company
  title: ''
  type: Newsroom
  url: https://irishopendata.com/media/rent-demo.mp4
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/c-mongan/ireland-mcp/blob/main/docs/self-hosting.md
- group: auth
  href: https://artifacts.apis.io/irishopendata-com/security/irishopendata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irishopendata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://irishopendata.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://irishopendata.com/#install
- group: operate
  title: ''
  type: Support
  url: https://irishopendata.com/#faq
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/c-mongan/ireland-mcp
- group: commercial
  title: ''
  type: License
  url: https://github.com/c-mongan/ireland-mcp/blob/main/LICENSE
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; attempts to fetch common spec URLs on the API host returned no content.
  evidence:
  - status: 0
    url: https://api.irishopendata.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Ireland MCP provides a free, read‑only, open‑source public data API for Ireland. It lets AI models like ChatGPT, Claude or Copilot answer questions about census, transport, weather, housing and the Dáil, citing official sources. No account or API key is required, and the service is fully transparent with source links and licences.
image: https://irishopendata.ie/social-card.png
layout: provider
modified: '2026-11-12'
name: Ireland MCP
nav: Providers
network: true
overview: 'Ireland MCP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Public Data, Ireland, Open Source, and Free.


  Ireland MCP''s developer surface includes documentation, getting-started guide, support, and 10 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 13.3
      score: 4.5
      weight: 0.15
    base: 11.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.19
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 17.4
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irishopendata-com/irishopendata-com-2026-12-08T221301.png
security:
- kind: domain-security
  name: Ireland MCP Domain Security
  slug: irishopendata-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: irishopendata-com
tags:
- Artificial Intelligence
- Public Data
- Ireland
- Open Source
- Free
website: https://irishopendata.com/
---
