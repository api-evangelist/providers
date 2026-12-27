---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, read-only, keyless remote MCP server (Streamable HTTP, protocol 2025-11-25) over the Callejear German street catalog, documenting five tools (callejear_get_coverage, callejear_search_municipal
  name: Callejear Deutschland MCP
  slug: callejear-deutschland-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/callejear-de/rate-limits/callejear-de-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callejear-de-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/callejear-de/conventions/callejear-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callejear-de-conventions.yml
- group: auth
  href: https://artifacts.apis.io/callejear-de/authentication/callejear-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callejear-de-authentication.yml
- group: design
  href: https://artifacts.apis.io/callejear-de/lifecycle/callejear-de-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callejear-de-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/callejear-de/llms/callejear-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callejear-de-llms.txt
- group: other
  href: https://artifacts.apis.io/callejear-de/hosts/callejear-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callejear-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/callejear-de/vendors/callejear-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callejear-de-vendors.yml
- group: auth
  href: https://artifacts.apis.io/callejear-de/security/callejear-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callejear-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callejear.de/
- group: docs
  title: Callejear Deutschland MCP
  type: Documentation
  url: https://callejear.de/mcp/
- group: company
  title: ''
  type: About
  url: https://callejear.de/ueber-uns/
- group: other
  title: ''
  type: Methodology
  url: https://callejear.de/methodik/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callejear.de/datenschutz/
- group: other
  title: ''
  type: Imprint
  url: https://callejear.de/impressum/
- group: other
  title: ''
  type: CookiePolicy
  url: https://callejear.de/cookies/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://callejear.de/llms.txt
- group: other
  title: ''
  type: Sitemap
  url: https://callejear.de/sitemap-index.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Habanacasta88
- group: other
  href: https://artifacts.apis.io/callejear-de/privacy/callejear-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callejear-de-privacy-policy.yml
created: '2026-11-03'
description: Callejear.de ("Straßendaten für ganz Deutschland") is a German street-data directory launched in 2026, operated by Yoel Castaño Peon per its Impressum. It publishes aggregated profiles for about 572,000 streets in 10,650 municipalities across all 16 German states, covering land values (Bodenrichtwerte), rent indices, public transport, schools, daycare, environment and broadband. The data comes from public sources such as OpenStreetMap, Zensus 2022, BORIS, UBA, BKG and the Breitbandatlas. It also runs a public, read-only, keyless remote MCP server (Streamable HTTP at https://callejear.de/api/mcp) that documents five street-catalog tools. The server is listed in the MCP registry as io.github.Habanacasta88/callejear-de.
image: https://callejear.de/og-image.svg
layout: provider
mcp_servers:
- description: ''
  name: Callejear.de MCP Server
  slug: mcp
modified: '2026-11-03'
name: Callejear.de
nav: Providers
network: true
overview: 'Callejear.de is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geospatial, Open Data, Germany, and Streets.


  Callejear.de''s developer surface includes authentication, documentation, and 17 more developer resources.'
plans:
- name: Callejear.de Plans Pricing
  plan_count: 0
  slug: callejear-de-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 7
  name: Callejear.de Rate Limits
  slug: callejear-de-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 13.3
      score: 10.4
      weight: 0.15
    base: 18.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 33.3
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
  previous_composite: 18.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callejear-de/callejear-de-2026-12-08T195219.png
security:
- kind: authentication
  name: Callejear.de Authentication
  slug: callejear-de-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Callejear.de Domain Security
  slug: callejear-de-domain-security
  summary_line: TLSv1.3
slug: callejear-de
tags:
- Company
- Geospatial
- Open Data
- Germany
- Streets
- Real Estate
- MCP
- Location Data
website: https://callejear.de/
---
