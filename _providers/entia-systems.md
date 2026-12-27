---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 41.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public REST API for ENTIA Systems providing entity resolution and verification services.
  name: ENTIA API
  slug: entia-api
- baseURL: https://api.entia.systems
  baseurl_source: declared
  description: 'ENTIA Systems API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: ENTIA Systems API
  slug: entia-systems-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/entia-systems/plans/entia-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entia-systems-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/entia-systems/rules/entia-systems-rules.yml
  title: ''
  type: Spectral
  url: rules/entia-systems-rules.yml
- group: design
  href: https://artifacts.apis.io/entia-systems/json-ld/entia-systems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entia-systems-context.jsonld
- group: design
  href: https://artifacts.apis.io/entia-systems/vocabulary/entia-systems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entia-systems-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/entia-systems/data-model/entia-systems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entia-systems-data-model.yml
- group: design
  href: https://artifacts.apis.io/entia-systems/conformance/entia-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entia-systems-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entia-systems/llms/entia-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entia-systems-llms.txt
- group: agent
  href: https://artifacts.apis.io/entia-systems/mcp/entia-systems-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entia-systems-mcp.yml
- group: auth
  href: https://artifacts.apis.io/entia-systems/well-known/entia-systems-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entia-systems-security.txt
- group: auth
  href: https://artifacts.apis.io/entia-systems/well-known/entia-systems-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entia-systems-api-security.txt
- group: agent
  href: https://artifacts.apis.io/entia-systems/well-known/entia-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entia-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/entia-systems/hosts/entia-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entia-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/entia-systems/vendors/entia-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entia-systems-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://entia.systems/sectores/security
- group: company
  title: ''
  type: Newsroom
  url: https://entia.systems/press
- group: auth
  href: https://artifacts.apis.io/entia-systems/security/entia-systems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entia-systems-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entia-systems/security/entia-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entia-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entia.systems/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://entia.systems/developers
- group: docs
  title: ''
  type: Documentation
  url: https://entia.systems/api-reference
- group: docs
  title: ''
  type: APIReference
  url: https://entia.systems/api-reference
- group: company
  title: ''
  type: Blog
  url: https://entia.systems/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ENTIA-IA
- group: commercial
  title: ''
  type: Pricing
  url: https://entia.systems/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entia.systems/legal/en/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entia.systems/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://entia.systems/trust-center
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entia-ia/entia-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://entia.systems/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract found at the API host despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://api.entia.systems/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: ENTIA Systems converts companies into canonical, machine-readable entities. The published registry maintains its own coverage, separate from other sources. It provides verified business identity infrastructure for AI systems, offering JSON‑LD, Schema.org, and Model Context Protocol data, with public APIs for entity resolution and verification across Europe and beyond.
image: https://entia.systems/assets/og-card.png
json_schemas:
- name: GetV1VerifyVatVatidResponse
  property_count: 7
  slug: entia-systems-get-v1-verify-vat-vatid-response
- name: PostApiV1AuditRequest
  property_count: 6
  slug: entia-systems-post-api-v1-audit-request
- name: PostApiV1AuditResponse
  property_count: 16
  slug: entia-systems-post-api-v1-audit-response
- name: PostApiV1McpCheckoutRequest
  property_count: 4
  slug: entia-systems-post-api-v1-mcp-checkout-request
- name: PostApiV1McpReferralClaimRequest
  property_count: 4
  slug: entia-systems-post-api-v1-mcp-referral-claim-request
- name: PostMcpRequest
  property_count: 4
  slug: entia-systems-post-mcp-request
jsonld:
- class_count: 15
  name: Entia Systems Context
  property_count: 37
  slug: entia-systems-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.entia.systems.
  name: ENTIA Systems MCP Server
  slug: entia-systems-mcp-yml
modified: '2026-11-06'
name: ENTIA Systems
nav: Providers
network: true
overview: 'ENTIA Systems is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Identity, Verification, Artificial Intelligence, Business, and Data.


  The ENTIA Systems catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ENTIA Systems'' developer surface includes documentation, API reference, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: ENTIA Systems Plans Pricing
  plan_count: 8
  slug: entia-systems-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ENTIA Systems API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 4
  slug: entia-systems-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 37.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 34.2
    discoverability: 78.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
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
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ENTIA Systems Domain Security
  slug: entia-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ENTIA Systems Vulnerability Disclosure
  slug: entia-systems-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: entia-systems
tags:
- Identity
- Verification
- Artificial Intelligence
- Business
- Data
website: https://entia.systems/
---
