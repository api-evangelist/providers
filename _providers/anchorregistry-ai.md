---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: AnchorRegistry Agentic Access
  operation_count: 21
  slug: anchorregistry-ai-agentic-access
  summary_line: 21 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.anchorregistry.ai
  baseurl_source: declared
  description: The account API from AnchorRegistry — 5 operation(s) for account.
  name: AnchorRegistry Account API
  slug: anchorregistry-ai-account-api
- baseURL: https://api.anchorregistry.ai
  baseurl_source: declared
  description: The discovery API from AnchorRegistry — 1 operation(s) for discovery.
  name: AnchorRegistry Discovery API
  slug: anchorregistry-ai-discovery-api
- baseURL: https://api.anchorregistry.ai
  baseurl_source: declared
  description: The register API from AnchorRegistry — 9 operation(s) for register.
  name: AnchorRegistry Register API
  slug: anchorregistry-ai-register-api
- baseURL: https://api.anchorregistry.ai
  baseurl_source: declared
  description: The system API from AnchorRegistry — 3 operation(s) for system.
  name: AnchorRegistry System API
  slug: anchorregistry-ai-system-api
- baseURL: https://api.anchorregistry.ai
  baseurl_source: declared
  description: The verify API from AnchorRegistry — 3 operation(s) for verify.
  name: AnchorRegistry Verify API
  slug: anchorregistry-ai-verify-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/anchorregistry-ai/agentic-access/anchorregistry-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anchorregistry-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/anchorregistry-ai/plans/anchorregistry-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anchorregistry-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anchorregistry-ai/rules/anchorregistry-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/anchorregistry-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/anchorregistry-ai/json-ld/anchorregistry-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anchorregistry-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/anchorregistry-ai/vocabulary/anchorregistry-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anchorregistry-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anchorregistry-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anchorregistry-ai/data-model/anchorregistry-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anchorregistry-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/anchorregistry-ai/errors/anchorregistry-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anchorregistry-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anchorregistry-ai/conformance/anchorregistry-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anchorregistry-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anchorregistry-ai/llms/anchorregistry-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anchorregistry-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/anchorregistry-ai/mcp/anchorregistry-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anchorregistry-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/anchorregistry-ai/mcp/anchorregistry-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anchorregistry-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anchorregistry-ai/well-known/anchorregistry-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anchorregistry-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/anchorregistry-ai/hosts/anchorregistry-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anchorregistry-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/anchorregistry-ai/vendors/anchorregistry-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anchorregistry-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/anchorregistry-ai/packages/anchorregistry-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/anchorregistry-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/anchorregistry-ai/packages/anchorregistry-ai-packages.yml
  title: ''
  type: Packages
  url: packages/anchorregistry-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/anchorregistry-ai/security/anchorregistry-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchorregistry-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anchorregistry.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anchorregistry.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://anchorregistry.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.anchorregistry.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://anchorregistry.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://anchorregistry.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://anchorregistry.ai/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anchorregistry.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AnchorRegistry/ar-mcp
- group: commercial
  href: https://artifacts.apis.io/anchorregistry-ai/terms/anchorregistry-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anchorregistry-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anchorregistry-ai/eligibility/anchorregistry-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anchorregistry-ai-eligibility.yml
created: '2026-11-01'
description: AnchorRegistry™ — The open provenance layer for the agentic economy. AnchorRegistry offers an immutable provenance infrastructure that lets creators, agents, and developers anchor their work on-chain, verify AR‑IDs, and maintain permanent public fingerprints. The platform supports a wide range of artifact types, from code and data to media and reports, and provides tools for pricing, settlement on Base L2, and integration via API for autonomous agents.
finops:
- has_sources: true
  method: derived
  name: AnchorRegistry Finops
  primary_unit: ''
  service_category: ''
  slug: anchorregistry-ai-finops
  template: true
image: https://anchorregistry.ai/_next/image?url=%2Fanchor.png&w=96&q=75
json_schemas:
- name: AccountRegistrationRequest
  property_count: 65
  slug: anchorregistry-ai-account-registration-request
- name: AccountRequest
  property_count: 4
  slug: anchorregistry-ai-account-request
- name: PendingRegistrationRequest
  property_count: 84
  slug: anchorregistry-ai-pending-registration-request
- name: RetractionRequest
  property_count: 5
  slug: anchorregistry-ai-retraction-request
- name: StatusResponse
  property_count: 7
  slug: anchorregistry-ai-status-response
- name: TreeResponse
  property_count: 5
  slug: anchorregistry-ai-tree-response
jsonld:
- class_count: 18
  name: Anchorregistry Ai Context
  property_count: 139
  slug: anchorregistry-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.anchorregistry.ai.
  name: AnchorRegistry MCP Server
  slug: anchorregistry-ai-mcp-yml
modified: '2026-11-01'
name: AnchorRegistry
nav: Providers
network: true
overview: 'AnchorRegistry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Discovery API, Register API, and 2 more. Tagged areas include Provenance, Onchain, Artificial Intelligence, Data, and Artifacts.


  The AnchorRegistry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnchorRegistry''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, and 24 more developer resources.'
plans:
- name: AnchorRegistry Plans Pricing
  plan_count: 5
  slug: anchorregistry-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: AnchorRegistry Rate Limits
  slug: anchorregistry-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: AnchorRegistry API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 2
  slug: anchorregistry-ai-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.05
  coverage:
    artifact_dirs: 39
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 55.1
    developer_ergonomics: 50.5
    discoverability: 85.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anchorregistry-ai/anchorregistry-ai-2026-12-08T192221.png
security:
- kind: authentication
  name: AnchorRegistry Authentication
  slug: anchorregistry-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AnchorRegistry Domain Security
  slug: anchorregistry-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: verify-arid
  slug: anchorregistry-ai-verify-arid
  url: https://artifacts.apis.io/anchorregistry-ai/skills/anchorregistry-ai-verify-arid.md
slug: anchorregistry-ai
tags:
- Provenance
- Onchain
- Artificial Intelligence
- Data
- Artifacts
website: https://anchorregistry.ai/
---
