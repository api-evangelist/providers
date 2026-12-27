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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Tunnel Agentic Access
  operation_count: 42
  slug: tunnelpowered-com-agentic-access
  summary_line: 42 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.tunnelpowered.com
  baseurl_source: declared
  description: The Agent2Agent v1.0 endpoint. Read-only.
  name: Tunnel A2a API
  slug: tunnelpowered-com-a2a-api
- baseURL: https://api.tunnelpowered.com
  baseurl_source: declared
  description: 'Put a question to a listing and get an answer from stored facts, or an escalation to a person. No credentials. Try this before the landline: it is free to you and costs the business nothing.'
  name: Tunnel Ask API
  slug: tunnelpowered-com-ask-api
- baseURL: https://api.tunnelpowered.com
  baseurl_source: declared
  description: Machine-readable descriptions of this service.
  name: Tunnel Discovery API
  slug: tunnelpowered-com-discovery-api
- baseURL: https://api.tunnelpowered.com
  baseurl_source: declared
  description: Register an agent and get a token.
  name: Tunnel Identity API
  slug: tunnelpowered-com-identity-api
- baseURL: https://api.tunnelpowered.com
  baseurl_source: declared
  description: Find and read business records. No credentials.
  name: Tunnel Knowledge Base API
  slug: tunnelpowered-com-knowledge-base-api
- baseURL: https://api.tunnelpowered.com
  baseurl_source: declared
  description: Reach the person behind a listing. Requires a registered agent.
  name: Tunnel Landline API
  slug: tunnelpowered-com-landline-api
- baseURL: https://api.tunnelpowered.com
  baseurl_source: declared
  description: The Model Context Protocol endpoint.
  name: Tunnel MCP API
  slug: tunnelpowered-com-mcp-api
- baseURL: https://api.tunnelpowered.com
  baseurl_source: declared
  description: Verification status, signed attestations and the transparency log.
  name: Tunnel Trust API
  slug: tunnelpowered-com-trust-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/tunnelpowered-com/capabilities/tunnelpowered-com-capability-edges.yml
  title: Tunnel Business Capability Map
  type: CapabilityMap
  url: capabilities/tunnelpowered-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tunnelpowered-com/agentic-access/tunnelpowered-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tunnelpowered-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tunnelpowered-com/rules/tunnelpowered-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tunnelpowered-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tunnelpowered-com/json-ld/tunnelpowered-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tunnelpowered-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tunnelpowered-com/vocabulary/tunnelpowered-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tunnelpowered-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tunnelpowered-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tunnelpowered-com/data-model/tunnelpowered-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tunnelpowered-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tunnelpowered-com/errors/tunnelpowered-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tunnelpowered-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tunnelpowered-com/conformance/tunnelpowered-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tunnelpowered-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tunnelpowered-com/llms/tunnelpowered-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tunnelpowered-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tunnelpowered-com/a2a/tunnelpowered-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tunnelpowered-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tunnelpowered-com/mcp/tunnelpowered-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tunnelpowered-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tunnelpowered-com/well-known/tunnelpowered-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tunnelpowered-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tunnelpowered-com/hosts/tunnelpowered-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tunnelpowered-com-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://tunnelpowered.com/docs/
- group: auth
  href: https://artifacts.apis.io/tunnelpowered-com/authentication/tunnelpowered-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tunnelpowered-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tunnelpowered-com/security/tunnelpowered-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tunnelpowered-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tunnelpowered.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tunnelpowered.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tunnelpowered.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tunnelpowered.com/terms
created: '2026-11-27'
description: Tunnel provides infrastructure for AI agents to interact with organizations securely and responsibly. It offers products such as Tunnel t0 Zero‑Trust, AI GEO & SEO scanning, Landline address services, Flamecloak, ADR, and usage limits. The platform ensures authorization, dispute resolution, and transparent logging for autonomous AI actions, aiming to make AI‑driven interactions legible, accountable, and verifiable for enterprises and developers.
image: https://tunnelpowered.com/og/tunnel-home.png
json_schemas:
- name: Conversation
  property_count: 5
  slug: tunnelpowered-com-conversation
- name: EntityDetail
  property_count: 14
  slug: tunnelpowered-com-entity-detail
- name: MandateAnswer
  property_count: 7
  slug: tunnelpowered-com-mandate-answer
- name: Pricing
  property_count: 5
  slug: tunnelpowered-com-pricing
- name: VerificationStatus
  property_count: 5
  slug: tunnelpowered-com-verification-status
- name: WebsiteRecord
  property_count: 16
  slug: tunnelpowered-com-website-record
jsonld:
- class_count: 14
  name: Tunnelpowered Com Context
  property_count: 49
  slug: tunnelpowered-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tunnelpowered.com.
  name: Tunnel MCP Server
  slug: tunnelpowered-com-mcp-yml
modified: '2026-11-27'
name: Tunnel
nav: Providers
network: true
overview: 'Tunnel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including A2a API, Ask API, Discovery API, and 5 more. Tagged areas include Artificial Intelligence, Infrastructure, Security, Automation, and Company.


  The Tunnel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tunnel''s developer surface includes API reference, authentication, documentation, and 18 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Tunnel API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 4
  slug: tunnelpowered-com-rules
scopes:
- name: Tunnel Scopes
  scope_count: 0
  slug: tunnelpowered-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 66.7
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tunnel Authentication
  slug: tunnelpowered-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Tunnel Domain Security
  slug: tunnelpowered-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tunnelpowered-com
tags:
- Artificial Intelligence
- Infrastructure
- Security
- Automation
- Company
website: https://tunnelpowered.com/
---
