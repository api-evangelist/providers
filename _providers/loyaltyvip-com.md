---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: LoyaltyVIP Agentic Access
  operation_count: 16
  slug: loyaltyvip-com-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://nbhagdwegk.execute-api.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The key owner''s account (scope: read).'
  name: LoyaltyVIP Account API
  slug: loyaltyvip-com-account-api
- baseURL: https://nbhagdwegk.execute-api.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Public casino directory (no key).
  name: LoyaltyVIP Directory API
  slug: loyaltyvip-com-directory-api
- baseURL: https://nbhagdwegk.execute-api.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Comps, tier-match, predictions, responsible gaming, host discovery, tax.
  name: LoyaltyVIP Features API
  slug: loyaltyvip-com-features-api
- baseURL: https://nbhagdwegk.execute-api.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Full player & host action surface via POST /v1/player.
  name: LoyaltyVIP Player API
  slug: loyaltyvip-com-player-api-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/loyaltyvip-com/capabilities/loyaltyvip-com-capability-edges.yml
  title: LoyaltyVIP Business Capability Map
  type: CapabilityMap
  url: capabilities/loyaltyvip-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/loyaltyvip-com/agentic-access/loyaltyvip-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loyaltyvip-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/loyaltyvip-com/plans/loyaltyvip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loyaltyvip-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loyaltyvip-com/rules/loyaltyvip-com-rules.yml
  title: ''
  type: Spectral
  url: rules/loyaltyvip-com-rules.yml
- group: design
  href: https://artifacts.apis.io/loyaltyvip-com/json-ld/loyaltyvip-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loyaltyvip-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/loyaltyvip-com/vocabulary/loyaltyvip-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loyaltyvip-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loyaltyvip-com/data-model/loyaltyvip-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loyaltyvip-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/loyaltyvip-com/conventions/loyaltyvip-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/loyaltyvip-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/loyaltyvip-com/conventions/loyaltyvip-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loyaltyvip-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/loyaltyvip-com/errors/loyaltyvip-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loyaltyvip-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loyaltyvip-com/conformance/loyaltyvip-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loyaltyvip-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loyaltyvip-com/llms/loyaltyvip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loyaltyvip-com-llms.txt
- group: other
  href: https://artifacts.apis.io/loyaltyvip-com/a2a/loyaltyvip-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/loyaltyvip-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/loyaltyvip-com/mcp/loyaltyvip-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/loyaltyvip-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/loyaltyvip-com/mcp/loyaltyvip-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loyaltyvip-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loyaltyvip-com/well-known/loyaltyvip-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loyaltyvip-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/loyaltyvip-com/hosts/loyaltyvip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loyaltyvip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/loyaltyvip-com/vendors/loyaltyvip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loyaltyvip-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/loyaltyvip-com/packages/loyaltyvip-com-packages.yml
  title: ''
  type: Packages
  url: packages/loyaltyvip-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@loyaltyvip/sdk
- group: start
  title: ''
  type: Login
  url: https://loyaltyvip.com/auth/sign-in
- group: auth
  href: https://artifacts.apis.io/loyaltyvip-com/authentication/loyaltyvip-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loyaltyvip-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/loyaltyvip-com/security/loyaltyvip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loyaltyvip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loyaltyvip.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://loyaltyvip.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://loyaltyvip.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://loyaltyvip.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://loyaltyvip.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loyaltyvip.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loyaltyvip.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://loyaltyvip.com/support
created: '2026-11-17'
description: LoyaltyVIP provides a casino player intelligence platform that aggregates session data, theoretical win (theo) calculations, and tier matching across multiple casino properties. Built from a private spreadsheet, it offers players a consolidated view of their value, enabling transparent offers and compensation. The service emphasizes data encryption, portability, and tools that empower serious casino players to understand and leverage their play history.
image: https://loyaltyvip.com/og-image.jpg
json_schemas:
- name: Casino
  property_count: 23
  slug: loyaltyvip-com-casino
- name: Offer
  property_count: 7
  slug: loyaltyvip-com-offer
- name: TierLadderFreshness
  property_count: 5
  slug: loyaltyvip-com-tier-ladder-freshness
- name: Tier
  property_count: 11
  slug: loyaltyvip-com-tier
- name: Trip
  property_count: 10
  slug: loyaltyvip-com-trip
- name: UserTier
  property_count: 8
  slug: loyaltyvip-com-user-tier
jsonld:
- class_count: 9
  name: Loyaltyvip Com Context
  property_count: 59
  slug: loyaltyvip-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at loyaltyvip.com.
  name: LoyaltyVIP MCP Server
  slug: loyaltyvip-com-mcp-yml
modified: '2026-11-17'
name: LoyaltyVIP
nav: Providers
network: true
overview: 'LoyaltyVIP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Directory API, Features API, and 1 more. Tagged areas include Casinos, Player Intelligence, Loyalty, Data Analytics, and Gaming.


  The LoyaltyVIP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LoyaltyVIP''s developer surface includes authentication, documentation, API reference, pricing, support, and 26 more developer resources.'
plans:
- name: LoyaltyVIP Plans Pricing
  plan_count: 1
  slug: loyaltyvip-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: LoyaltyVIP API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: loyaltyvip-com-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.5
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/loyaltyvip-com/loyaltyvip-com-2026-12-08T225432.png
security:
- kind: authentication
  name: LoyaltyVIP Authentication
  slug: loyaltyvip-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LoyaltyVIP Domain Security
  slug: loyaltyvip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: loyaltyvip-com
tags:
- Casinos
- Player Intelligence
- Loyalty
- Data Analytics
- Gaming
website: https://loyaltyvip.com/
---
