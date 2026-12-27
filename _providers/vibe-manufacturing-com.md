---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://vibe-manufacturing.com
  baseurl_source: declared
  description: Vibe Manufacturing API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Vibe Manufacturing API
  slug: vibe-manufacturing-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/vibe-manufacturing-com/capabilities/vibe-manufacturing-com-capability-edges.yml
  title: Vibe Manufacturing Business Capability Map
  type: CapabilityMap
  url: capabilities/vibe-manufacturing-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vibe-manufacturing-com/plans/vibe-manufacturing-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibe-manufacturing-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vibe-manufacturing-com/rules/vibe-manufacturing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vibe-manufacturing-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vibe-manufacturing-com/json-ld/vibe-manufacturing-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vibe-manufacturing-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vibe-manufacturing-com/vocabulary/vibe-manufacturing-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vibe-manufacturing-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vibe-manufacturing-com/data-model/vibe-manufacturing-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vibe-manufacturing-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/vibe-manufacturing-com/authentication/vibe-manufacturing-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vibe-manufacturing-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/vibe-manufacturing-com/conformance/vibe-manufacturing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibe-manufacturing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vibe-manufacturing-com/llms/vibe-manufacturing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibe-manufacturing-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vibe-manufacturing-com/a2a/vibe-manufacturing-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vibe-manufacturing-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/vibe-manufacturing-com/mcp/vibe-manufacturing-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vibe-manufacturing-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vibe-manufacturing-com/mcp/vibe-manufacturing-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vibe-manufacturing-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vibe-manufacturing-com/well-known/vibe-manufacturing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibe-manufacturing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibe-manufacturing-com/hosts/vibe-manufacturing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibe-manufacturing-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibe-manufacturing.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibe-manufacturing.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vibe-manufacturing.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://vibe-manufacturing.com/guides
- group: start
  title: ''
  type: SignUp
  url: https://vibe-manufacturing.com/suppliers/register
- group: docs
  title: ''
  type: APIReference
  url: https://vibe-manufacturing.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/vibe-manufacturing-com/security/vibe-manufacturing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibe-manufacturing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibe-manufacturing.com/
created: '2026-11-28'
description: 'vibe-manufacturing-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://vibe-manufacturing.com/og.png
json_schemas:
- name: PostApiOauthTokenRequest
  property_count: 4
  slug: vibe-manufacturing-com-post-api-oauth-token-request
- name: PostApiOauthTokenResponse
  property_count: 3
  slug: vibe-manufacturing-com-post-api-oauth-token-response
- name: PostApiV1IngestCheckRequest
  property_count: 1
  slug: vibe-manufacturing-com-post-api-v1-ingest-check-request
- name: PostApiV1ProjectRequest
  property_count: 6
  slug: vibe-manufacturing-com-post-api-v1-project-request
- name: PostApiV1RfqFilesRequest
  property_count: 1
  slug: vibe-manufacturing-com-post-api-v1-rfq-files-request
- name: PostApiV1RfqRequest
  property_count: 9
  slug: vibe-manufacturing-com-post-api-v1-rfq-request
jsonld:
- class_count: 11
  name: Vibe Manufacturing Com Context
  property_count: 21
  slug: vibe-manufacturing-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at vibe-manufacturing.com.
  name: Vibe Manufacturing MCP Server
  slug: vibe-manufacturing-com-mcp-yml
modified: '2026-11-28'
name: Vibe Manufacturing
nav: Providers
network: true
overview: 'Vibe Manufacturing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Prototype Sourcing, Contract Manufacturers, Hardware Manufacturing, and Factory Directory.


  The Vibe Manufacturing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vibe Manufacturing''s developer surface includes authentication, pricing, documentation, signup flow, API reference, and 17 more developer resources.'
plans:
- name: Vibe Manufacturing Plans Pricing
  plan_count: 6
  slug: vibe-manufacturing-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Vibe Manufacturing API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: vibe-manufacturing-com-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 34.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vibe Manufacturing Authentication
  slug: vibe-manufacturing-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Vibe Manufacturing Domain Security
  slug: vibe-manufacturing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vibe-manufacturing-com
tags:
- Prototype Sourcing
- Contract Manufacturers
- Hardware Manufacturing
- Factory Directory
website: https://vibe-manufacturing.com/
---
