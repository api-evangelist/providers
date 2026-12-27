---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_card: conformant
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RealYield Agentic Access
  operation_count: 5
  slug: realyield-co-uk-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.realyield.co.uk
  baseurl_source: declared
  description: Area yields and the site's content index, as JSON.
  name: RealYield Data API
  slug: realyield-co-uk-data-api
- baseURL: https://www.realyield.co.uk
  baseurl_source: declared
  description: The remote MCP server at https://www.realyield.co.uk/mcp.
  name: RealYield MCP API
  slug: realyield-co-uk-mcp-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/realyield-co-uk/capabilities/realyield-co-uk-capability-edges.yml
  title: RealYield Business Capability Map
  type: CapabilityMap
  url: capabilities/realyield-co-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/realyield-co-uk/agentic-access/realyield-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realyield-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/realyield-co-uk/rules/realyield-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/realyield-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/realyield-co-uk/vocabulary/realyield-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/realyield-co-uk-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/realyield-co-uk/authentication/realyield-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realyield-co-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/realyield-co-uk/errors/realyield-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/realyield-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/realyield-co-uk/conformance/realyield-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realyield-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/realyield-co-uk/llms/realyield-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realyield-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/realyield-co-uk/a2a/realyield-co-uk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/realyield-co-uk-a2a.yml
- group: agent
  href: https://artifacts.apis.io/realyield-co-uk/mcp/realyield-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/realyield-co-uk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/realyield-co-uk/well-known/realyield-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realyield-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/realyield-co-uk/hosts/realyield-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realyield-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/realyield-co-uk/vendors/realyield-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realyield-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/realyield-co-uk/scopes/realyield-co-uk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/realyield-co-uk-scopes.yml
- group: auth
  href: https://artifacts.apis.io/realyield-co-uk/security/realyield-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realyield-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realyield.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.realyield.co.uk/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.realyield.co.uk/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.realyield.co.uk/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.realyield.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.realyield.co.uk/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.realyield.co.uk/contact
created: '2026-11-22'
description: RealYield provides free, read‑only UK property investment calculators and data APIs. It offers tools for deal checking, yield calculations, tax and mortgage insights, and a catalog of JSON data on property yields, costs and regulations. The service is keyless, open to developers and AI agents, and includes an OpenAPI 3.1 specification. All data is sourced from official ONS and HM Land Registry under the Open Government Licence v3.0.
image: https://www.realyield.co.uk/dashboard_mockup.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.realyield.co.uk requiring OAuth.
  name: RealYield MCP Server
  slug: realyield-co-uk-mcp-yml
modified: '2026-11-22'
name: RealYield
nav: Providers
network: true
overview: 'RealYield publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Data API and MCP API. Tagged areas include Calculators, Guides, Templates, UK Landlords, and Property Yield.


  The RealYield catalog on APIs.io includes 1 Spectral governance ruleset.


  RealYield''s developer surface includes authentication, documentation, API reference, support, and 18 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: RealYield API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: realyield-co-uk-rules
scopes:
- name: RealYield Scopes
  scope_count: 1
  slug: realyield-co-uk-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RealYield Authentication
  slug: realyield-co-uk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RealYield Domain Security
  slug: realyield-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: realyield-co-uk
tags:
- Calculators
- Guides
- Templates
- UK Landlords
- Property Yield
- Tax Guidance
- Tenancy Documents
website: https://realyield.co.uk/
---
