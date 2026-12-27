---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Trusgent Agentic Access
  operation_count: 22
  slug: trusgent-com-agentic-access
  summary_line: 22 operations · 5 acting
api_count: 1
apis:
- baseURL: https://www.trusgent.com
  baseurl_source: declared
  description: The Agent Preview API from Trusgent, for agent preview.
  name: Trusgent Agent Preview API
  slug: trusgent-com-agent-preview-api
- baseURL: https://www.trusgent.com
  baseurl_source: declared
  description: The Agents API from Trusgent, for agents.
  name: Trusgent Agents API
  slug: trusgent-com-agents-api
- baseURL: https://www.trusgent.com
  baseurl_source: declared
  description: The B API from Trusgent, for b.
  name: Trusgent B API
  slug: trusgent-com-b-api
- baseURL: https://www.trusgent.com
  baseurl_source: declared
  description: The Companies Registry API from Trusgent, for companies registry.
  name: Trusgent Companies Registry API
  slug: trusgent-com-companies-registry-api
- baseURL: https://www.trusgent.com
  baseurl_source: declared
  description: The Rankings API from Trusgent, for rankings.
  name: Trusgent Rankings API
  slug: trusgent-com-rankings-api
- baseURL: https://www.trusgent.com
  baseurl_source: declared
  description: The Registry API from Trusgent, for registry.
  name: Trusgent Registry API
  slug: trusgent-com-registry-api
- baseURL: https://www.trusgent.com
  baseurl_source: declared
  description: The Search API from Trusgent, for search.
  name: Trusgent Search API
  slug: trusgent-com-search-api
- baseURL: https://www.trusgent.com
  baseurl_source: declared
  description: The T API from Trusgent, for t.
  name: Trusgent T API
  slug: trusgent-com-t-api
- baseURL: https://www.trusgent.com
  baseurl_source: declared
  description: The Verify API from Trusgent, for verify.
  name: Trusgent Verify API
  slug: trusgent-com-verify-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/trusgent-com/capabilities/trusgent-com-capability-edges.yml
  title: Trusgent Business Capability Map
  type: CapabilityMap
  url: capabilities/trusgent-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trusgent-com/agentic-access/trusgent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trusgent-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trusgent-com/plans/trusgent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trusgent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trusgent-com/rules/trusgent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trusgent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trusgent-com/json-ld/trusgent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trusgent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trusgent-com/vocabulary/trusgent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trusgent-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trusgent-com/data-model/trusgent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trusgent-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trusgent-com/errors/trusgent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trusgent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trusgent-com/conformance/trusgent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trusgent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trusgent-com/llms/trusgent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trusgent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trusgent-com/mcp/trusgent-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trusgent-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trusgent-com/well-known/trusgent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trusgent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trusgent-com/hosts/trusgent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trusgent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trusgent-com/vendors/trusgent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trusgent-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.trusgent.com/en/sign-up?next=%2Fen
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trusgent.com/en/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Trusgent
- group: auth
  href: https://artifacts.apis.io/trusgent-com/authentication/trusgent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trusgent-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trusgent-com/security/trusgent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trusgent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trusgent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.trusgent.com/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.trusgent.com/en/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trusgent.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trusgent.com/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.trusgent.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.trusgent.com/en/contact
created: '2026-11-27'
description: Trusgent provides a trust infrastructure layer for the emerging agent economy, offering verifiable, structured identity, reputation, and trust scores for agents, businesses, and services. Their platform includes AgentID, AgentCert, AgentLedger, and mutual reviews, enabling AI and personal agents to discover, verify, and interact with trusted entities via open APIs and MCP tools. The company focuses on transparency, fairness, and machine‑readable data to support trustworthy AI applications and commerce.
image: https://www.trusgent.com/opengraph-image
json_schemas:
- name: AgentPreview
  property_count: 7
  slug: trusgent-com-agent-preview
- name: MergedRegistryProfile
  property_count: 10
  slug: trusgent-com-merged-registry-profile
- name: RegistryRecord
  property_count: 14
  slug: trusgent-com-registry-record
- name: SearchResult
  property_count: 10
  slug: trusgent-com-search-result
- name: TrusgentProfile
  property_count: 20
  slug: trusgent-com-trusgent-profile
- name: TrustScoreResponse
  property_count: 9
  slug: trusgent-com-trust-score-response
jsonld:
- class_count: 15
  name: Trusgent Com Context
  property_count: 89
  slug: trusgent-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.trusgent.com requiring an API key.
  name: Trusgent MCP Server
  slug: trusgent-com-mcp-yml
modified: '2026-11-27'
name: Trusgent
nav: Providers
network: true
overview: 'Trusgent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent Preview API, Agents API, B API, and 6 more. Tagged areas include Identity, TrustLayer, AI verification, Agent Infrastructure, and OpenAPI.


  The Trusgent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trusgent''s developer surface includes signup flow, pricing, authentication, documentation, API reference, engineering blog, support, and 19 more developer resources.'
plans:
- name: Trusgent Plans Pricing
  plan_count: 3
  slug: trusgent-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Trusgent API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 1
  slug: trusgent-com-rules
score:
  band: developing
  composite: 45.7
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
    base: 45.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.2
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
security:
- kind: authentication
  name: Trusgent Authentication
  slug: trusgent-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Trusgent Domain Security
  slug: trusgent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trusgent-com
tags:
- Identity
- TrustLayer
- AI verification
- Agent Infrastructure
- OpenAPI
- portable identifier
website: https://www.trusgent.com/
---
