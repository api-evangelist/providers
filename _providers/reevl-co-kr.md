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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/reevl-co-kr/security/reevl-co-kr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/reevl-co-kr-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/reevl-co-kr/llms/reevl-co-kr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reevl-co-kr-llms.txt
- group: agent
  href: https://artifacts.apis.io/reevl-co-kr/mcp/reevl-co-kr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reevl-co-kr-mcp.yml
- group: auth
  href: https://artifacts.apis.io/reevl-co-kr/well-known/reevl-co-kr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reevl-co-kr-security.txt
- group: agent
  href: https://artifacts.apis.io/reevl-co-kr/well-known/reevl-co-kr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reevl-co-kr-well-known.yml
- group: other
  href: https://artifacts.apis.io/reevl-co-kr/hosts/reevl-co-kr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reevl-co-kr-hosts.yml
- group: other
  href: https://artifacts.apis.io/reevl-co-kr/vendors/reevl-co-kr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reevl-co-kr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reevl.co.kr/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reevl.co.kr/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://reevl.co.kr/open/press
- group: other
  title: ''
  type: Leadership
  url: https://reevl.co.kr/open/team
- group: auth
  href: https://artifacts.apis.io/reevl-co-kr/security/reevl-co-kr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reevl-co-kr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reevl-co-kr/security/reevl-co-kr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reevl-co-kr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reevl.co.kr/
coverage:
  checked: '2026-11-23'
  detail: The provider's website returns only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://reevl.co.kr/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: 리블 (Reevl) provides a real‑estate analytics platform in South Korea, offering AI‑driven price forecasts, market trends, and property data based on extensive transaction records from the Ministry of Land, Infrastructure and Transport. The service presents a web portal and mobile app that visualize housing market information, enabling users to explore complex‑level details, compare neighborhoods, and access investment insights.
image: https://reevl.co.kr/og-reevl.png
layout: provider
mcp_servers:
- description: Remote MCP server at reevl.co.kr.
  name: 리블 (Reevl) MCP Server
  slug: reevl-co-kr-mcp-yml
modified: '2026-11-22'
name: 리블 (Reevl)
nav: Providers
network: true
overview: 리블 (Reevl) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Analytics, Artificial Intelligence, South Korea, and Property Data.
random_paper: 23
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 11.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 71.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 리블 (Reevl) Domain Security
  slug: reevl-co-kr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 리블 (Reevl) Vulnerability Disclosure
  slug: reevl-co-kr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: reevl-co-kr
tags:
- Real Estate
- Analytics
- Artificial Intelligence
- South Korea
- Property Data
website: https://reevl.co.kr/
---
