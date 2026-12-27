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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Firmastat Agentic Access
  operation_count: 10
  slug: firmastat-cz-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://firmastat.cz
  baseurl_source: declared
  description: The Firma API from Firmastat — 3 operation(s) for firma.
  name: Firmastat Firma API
  slug: firmastat-cz-firma-api
- baseURL: https://firmastat.cz
  baseurl_source: declared
  description: The Firmy API from Firmastat — 1 operation(s) for firmy.
  name: Firmastat Firmy API
  slug: firmastat-cz-firmy-api
- baseURL: https://firmastat.cz
  baseurl_source: declared
  description: The Health API from Firmastat — 1 operation(s) for health.
  name: Firmastat Health API
  slug: firmastat-cz-health-api
- baseURL: https://firmastat.cz
  baseurl_source: declared
  description: The Osoba API from Firmastat — 1 operation(s) for osoba.
  name: Firmastat Osoba API
  slug: firmastat-cz-osoba-api
- baseURL: https://firmastat.cz
  baseurl_source: declared
  description: The Osoby API from Firmastat — 1 operation(s) for osoby.
  name: Firmastat Osoby API
  slug: firmastat-cz-osoby-api
- baseURL: https://firmastat.cz
  baseurl_source: declared
  description: The Suggest API from Firmastat — 1 operation(s) for suggest.
  name: Firmastat Suggest API
  slug: firmastat-cz-suggest-api
- baseURL: https://firmastat.cz
  baseurl_source: declared
  description: The Vyhledavani API from Firmastat — 2 operation(s) for vyhledavani.
  name: Firmastat Vyhledavani API
  slug: firmastat-cz-vyhledavani-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/firmastat-cz/capabilities/firmastat-cz-capability-edges.yml
  title: Firmastat Business Capability Map
  type: CapabilityMap
  url: capabilities/firmastat-cz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/firmastat-cz/agentic-access/firmastat-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firmastat-cz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/firmastat-cz/rules/firmastat-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/firmastat-cz-rules.yml
- group: auth
  href: https://artifacts.apis.io/firmastat-cz/security/firmastat-cz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/firmastat-cz-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/firmastat-cz/errors/firmastat-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firmastat-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firmastat-cz/conformance/firmastat-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firmastat-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firmastat-cz/mcp/firmastat-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firmastat-cz-mcp.yml
- group: auth
  href: https://artifacts.apis.io/firmastat-cz/well-known/firmastat-cz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firmastat-cz-security.txt
- group: agent
  href: https://artifacts.apis.io/firmastat-cz/well-known/firmastat-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firmastat-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/firmastat-cz/hosts/firmastat-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firmastat-cz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/firmastat-cz/authentication/firmastat-cz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firmastat-cz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/firmastat-cz/security/firmastat-cz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firmastat-cz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/firmastat-cz/security/firmastat-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firmastat-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firmastat.cz/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://firmastat.cz/.well-known/agent-skills/index.json
created: '2026-11-08'
description: Firmastat provides searchable information about Czech companies and entrepreneurs, sourcing data from the commercial register and the Economic Subjects Register (ARES). Users can query company details, identification numbers, tax IDs, and other public records, enabling easy access to official business information for research, compliance, and market analysis.
image: https://firmastat.cz/opengraph-image?eedcd14d44a39526
layout: provider
mcp_servers:
- description: Remote MCP server at firmastat.cz.
  name: Firmastat MCP Server
  slug: firmastat-cz-mcp-yml
modified: '2026-11-08'
name: Firmastat
nav: Providers
network: true
overview: 'Firmastat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Firma API, Firmy API, Health API, and 4 more. Tagged areas include Company, Czech, Business, Data, and Search.


  The Firmastat catalog on APIs.io includes 1 Spectral governance ruleset.


  Firmastat''s developer surface includes authentication and 14 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Firmastat API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 1
  slug: firmastat-cz-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.97
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 53.7
    developer_ergonomics: 17.9
    discoverability: 78.3
    operational_transparency: 9.5
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Firmastat Authentication
  slug: firmastat-cz-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Firmastat Domain Security
  slug: firmastat-cz-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Firmastat Vulnerability Disclosure
  slug: firmastat-cz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: firmastat-cz
tags:
- Company
- Czech
- Business
- Data
- Search
website: https://firmastat.cz/
---
