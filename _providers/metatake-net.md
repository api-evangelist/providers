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
- description: Film‑criticism data API providing endpoints for films, directors, locations, and related concepts.
  name: Metatake API
  slug: metatake-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/metatake-net/security/metatake-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/metatake-net-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/metatake-net/llms/metatake-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metatake-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/metatake-net/mcp/metatake-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/metatake-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/metatake-net/well-known/metatake-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/metatake-net-security.txt
- group: agent
  href: https://artifacts.apis.io/metatake-net/well-known/metatake-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metatake-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/metatake-net/hosts/metatake-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metatake-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/metatake-net/vendors/metatake-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metatake-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metatake.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metatake.net/privacy
- group: company
  title: ''
  type: Blog
  url: https://metatake.net/blog
- group: auth
  href: https://artifacts.apis.io/metatake-net/security/metatake-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/metatake-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/metatake-net/security/metatake-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metatake-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metatake.net/
coverage:
  checked: '2026-11-18'
  detail: The provider's API documentation is a JavaScript‑rendered site with no publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://metatake.net/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Metatake is a cinephile‑focused companion platform that scores films for users, offers curated recommendations, and maps movies, directors, genres, and cinematic concepts. It provides a personal “My Cinema” space, a scoring engine called TakeScore, and a visual map of film locations and connections. The service integrates with streaming services, offers iOS and Android apps, and includes editorial content, newsletters, and community features. Based in Seoul, Republic of Korea, Metatake aims to deepen film appreciation through data‑driven insights and interactive exploration.
image: https://metatake.net/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at metatake.net.
  name: Metatake MCP Server
  slug: metatake-net-mcp-yml
modified: '2026-11-18'
name: Metatake
nav: Providers
network: true
overview: 'Metatake is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Film, Recommendations, and Community.


  Metatake''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metatake-net/metatake-net-2026-12-08T230953.png
security:
- kind: domain-security
  name: Metatake Domain Security
  slug: metatake-net-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Metatake Vulnerability Disclosure
  slug: metatake-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: metatake-net
tags:
- Company
- Film
- Recommendations
- Community
website: https://metatake.net/
---
