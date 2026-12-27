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
    mcp_registry_listing: hosted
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Facility management procurement API documented at the provider's MCP page.
  name: Properly.fm API
  slug: properlyfm-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/properly-fm/llms/properly-fm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/properly-fm-llms.txt
- group: agent
  href: https://artifacts.apis.io/properly-fm/mcp/properly-fm-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/properly-fm-mcp.yml
- group: other
  href: https://artifacts.apis.io/properly-fm/hosts/properly-fm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/properly-fm-hosts.yml
- group: other
  href: https://artifacts.apis.io/properly-fm/vendors/properly-fm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/properly-fm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/properly-fm/security/properly-fm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/properly-fm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://properly.fm/
- group: docs
  title: ''
  type: Documentation
  url: https://properly.fm/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dgfm.dk/privatliv
- group: start
  title: ''
  type: GettingStarted
  url: https://properly.fm/udbud
coverage:
  checked: '2026-11-22'
  detail: The provider's documentation at https://properly.fm/mcp contains no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://properly.fm/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Properly.fm is a Danish platform that helps property owners and managers run competitive procurement of facility services such as cleaning, landscaping, and winter maintenance across all their buildings. Developed by Damsgaard FM, it offers analytics, risk reporting, and a streamlined process to achieve cost savings of over 30% on service contracts.
image: https://properly.fm/og/forside.png
layout: provider
mcp_servers:
- description: Remote MCP server at properly.fm.
  name: Properly.fm MCP Server
  slug: properly-fm-mcp-yml
modified: '2026-11-22'
name: Properly.fm
nav: Providers
network: true
overview: 'Properly.fm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Procurement, Analytics, Facility Services, and Denmark.


  Properly.fm''s developer surface includes documentation, getting-started guide, and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Properly.fm Domain Security
  slug: properly-fm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: properly-fm
tags:
- Property Management
- Procurement
- Analytics
- Facility Services
- Denmark
- Company
website: https://properly.fm/
---
