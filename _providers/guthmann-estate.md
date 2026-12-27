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
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 5.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for real‑estate data and services as described on the provider's documentation pages.
  name: Guthmann Estate API
  slug: guthmann-estate-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/guthmann-estate/conformance/guthmann-estate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guthmann-estate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/guthmann-estate/mcp/guthmann-estate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/guthmann-estate-mcp.yml
- group: other
  href: https://artifacts.apis.io/guthmann-estate/hosts/guthmann-estate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guthmann-estate-hosts.yml
- group: other
  href: https://artifacts.apis.io/guthmann-estate/vendors/guthmann-estate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guthmann-estate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guthmann.estate/en/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guthmann.estate/en/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GuthmannEstate
- group: docs
  title: ''
  type: Documentation
  url: https://guthmann.estate/en/market-intelligence/insights/guides/
- group: auth
  href: https://artifacts.apis.io/guthmann-estate/security/guthmann-estate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guthmann-estate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guthmann.estate/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI or other machine‑readable contract is published; attempts to fetch common spec URLs returned 404 or auth‑required responses.
  evidence:
  - status: 404
    url: https://api.guthmann.estate/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Guthmann Estate GmbH is a Berlin‑based real‑estate agency specializing in data‑driven property sales and investments. They help clients realize home‑ownership dreams and secure future investments through expertise in condominiums, capital‑asset properties, and multi‑family houses in Berlin. Their services combine market analysis, personalized consulting, and modern digital tools to match buyers with suitable properties, ensuring transparent transactions and long‑term value.
image: https://guthmann.estate/api/og/de/default.png
layout: provider
mcp_servers:
- description: Remote MCP server at guthmann.estate.
  name: Guthmann Estate GmbH MCP Server
  slug: guthmann-estate-mcp-yml
modified: '2026-11-10'
name: Guthmann Estate GmbH
nav: Providers
network: true
overview: 'Guthmann Estate GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Berlin, Property, and Agency.


  Guthmann Estate GmbH''s developer surface includes documentation and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 11.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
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
    developer_ergonomics: 9.3
    discoverability: 51.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guthmann-estate/guthmann-estate-2026-12-08T213626.png
security:
- kind: domain-security
  name: Guthmann Estate GmbH Domain Security
  slug: guthmann-estate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: guthmann-estate
tags:
- Real Estate
- Berlin
- Property
- Agency
website: https://guthmann.estate/
---
