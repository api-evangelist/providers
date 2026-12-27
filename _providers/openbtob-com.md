---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides trade intelligence endpoints such as HS code lookup, duty rates, and company search.
  name: OpenBtoB API
  slug: openbtob-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/openbtob-com/security/openbtob-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/openbtob-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openbtob-com/authentication/openbtob-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openbtob-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/openbtob-com/conformance/openbtob-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openbtob-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openbtob-com/llms/openbtob-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openbtob-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/openbtob-com/mcp/openbtob-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openbtob-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/openbtob-com/well-known/openbtob-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openbtob-com-security.txt
- group: agent
  href: https://artifacts.apis.io/openbtob-com/well-known/openbtob-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openbtob-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openbtob-com/hosts/openbtob-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openbtob-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openbtob-com/vendors/openbtob-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openbtob-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openbtob.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openbtob.com/privacy
- group: start
  title: ''
  type: Login
  url: https://openbtob.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://openbtob.com/docs
- group: auth
  href: https://artifacts.apis.io/openbtob-com/security/openbtob-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openbtob-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openbtob-com/security/openbtob-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openbtob-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openbtob.com/
coverage:
  checked: '2026-11-20'
  detail: Documentation is HTML without a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec.
  evidence:
  - status: 200
    url: https://openbtob.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OpenBtoB provides global trade intelligence for small and medium-sized enterprises, offering tools to check HS codes, duty rates, and discover buyers and suppliers worldwide. The platform aims to simplify international trade compliance and market entry for businesses seeking reliable data and insights.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openbtob.com requiring an API key.
  name: OpenBtoB MCP Server
  slug: openbtob-com-mcp-yml
modified: '2026-11-19'
name: OpenBtoB
nav: Providers
network: true
overview: 'OpenBtoB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trade, Intelligence, Small Business, Global, and HS Codes.


  OpenBtoB''s developer surface includes authentication, documentation, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 20.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenBtoB Authentication
  slug: openbtob-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenBtoB Domain Security
  slug: openbtob-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenBtoB Vulnerability Disclosure
  slug: openbtob-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openbtob-com
tags:
- Trade
- Intelligence
- Small Business
- Global
- HS Codes
website: https://openbtob.com/
---
