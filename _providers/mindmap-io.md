---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: mindmap.io Agentic Access
  operation_count: 21
  slug: mindmap-io-agentic-access
  summary_line: 21 operations · 16 acting
api_count: 1
apis:
- description: Hosted remote MCP server over Streamable HTTP, protected by OAuth 2.1, exposing one tool per node API operation so MCP clients can read, build and grow maps; a stdio build of the same server is publis
  name: mindmap.io MCP Server
  slug: mindmap-io-mcp-server
- baseURL: https://mindmap.io
  baseurl_source: declared
  description: The attachments API from mindmap.io, for attachments.
  name: mindmap.io Attachments API
  slug: mindmap-io-attachments-api
- baseURL: https://mindmap.io
  baseurl_source: declared
  description: Pass the user's bug reports and ideas to the mindmap.io team.
  name: mindmap.io Feedback API
  slug: mindmap-io-feedback-api
- baseURL: https://mindmap.io
  baseurl_source: declared
  description: Generative operations that invoke the LLM on a node.
  name: mindmap.io Generation API
  slug: mindmap-io-generation-api
- baseURL: https://mindmap.io
  baseurl_source: declared
  description: Read a user's maps and their node trees.
  name: mindmap.io Maps API
  slug: mindmap-io-maps-api
- baseURL: https://mindmap.io
  baseurl_source: declared
  description: Read individual nodes and subtrees.
  name: mindmap.io Nodes API
  slug: mindmap-io-nodes-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/mindmap-io/agentic-access/mindmap-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mindmap-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mindmap-io/rate-limits/mindmap-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mindmap-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mindmap-io/plans/mindmap-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mindmap-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mindmap-io/rules/mindmap-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mindmap-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mindmap-io/json-ld/mindmap-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mindmap-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mindmap-io/vocabulary/mindmap-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mindmap-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mindmap-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mindmap-io/data-model/mindmap-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mindmap-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mindmap-io/changelog/mindmap-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mindmap-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mindmap-io/conventions/mindmap-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mindmap-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mindmap-io/conventions/mindmap-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mindmap-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://mindmap.io/privacy/#security
- group: auth
  href: https://artifacts.apis.io/mindmap-io/scopes/mindmap-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mindmap-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/mindmap-io/lifecycle/mindmap-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mindmap-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mindmap-io/errors/mindmap-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mindmap-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mindmap-io/conformance/mindmap-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mindmap-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mindmap-io/llms/mindmap-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mindmap-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mindmap-io/mcp/mindmap-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mindmap-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mindmap-io/mcp/mindmap-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mindmap-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mindmap-io/well-known/mindmap-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mindmap-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mindmap-io/well-known/mindmap-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindmap-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mindmap-io/hosts/mindmap-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mindmap-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mindmap-io/integrations/mindmap-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mindmap-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mindmap-io/vendors/mindmap-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mindmap-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mindmap-io/packages/mindmap-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mindmap-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mindmap-io/packages/mindmap-io-packages.yml
  title: ''
  type: Packages
  url: packages/mindmap-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://mindmap.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/mindmap-io/authentication/mindmap-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mindmap-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mindmap-io/security/mindmap-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mindmap-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mindmap-io/security/mindmap-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindmap-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mindmap.io/
- group: company
  title: ''
  type: Blog
  url: https://mindmap.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://mindmap.io/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://mindmap.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mindmap.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mindmap.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://mindmap.io/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://mindmap.io/faq/
- group: start
  title: ''
  type: SignUp
  url: https://mindmap.io/app/
- group: docs
  title: ''
  type: Documentation
  url: https://mindmap.io/auth.md
- group: start
  title: ''
  type: GettingStarted
  url: https://mindmap.io/blog/install-mindmap-io-in-your-agent/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mindmap.io/privacy/
created: '2026-12-25'
description: 'mindmap.io is agent-first mindmapping software: branching mindmaps where any node can be a prompt run against frontier AI models, with Milo, a built-in agent, building maps for you. It publishes an OpenAPI 3.1 node API for reading and building maps, running generation on nodes and attaching files, a hosted remote MCP server behind OAuth 2.1, a stdio MCP package and an installable agent skill so external agents such as Claude, ChatGPT, Gemini and Codex can create and edit maps.'
image: https://mindmap.io/og-default.png?v=c07e8c4a
json_schemas:
- name: Attachment
  property_count: 6
  slug: mindmap-io-attachment
- name: CreateNodeRequest
  property_count: 4
  slug: mindmap-io-create-node-request
- name: FeedbackRequest
  property_count: 5
  slug: mindmap-io-feedback-request
- name: Node
  property_count: 11
  slug: mindmap-io-node
- name: SubmitNodeResponse
  property_count: 3
  slug: mindmap-io-submit-node-response
- name: UpdateNodeRequest
  property_count: 9
  slug: mindmap-io-update-node-request
jsonld:
- class_count: 26
  name: Mindmap Io Context
  property_count: 45
  slug: mindmap-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mindmap.io over streamable HTTP requiring OAuth; 21 tools listed.
  name: mindmap.io MCP server
  slug: io-mindmap-mindmapio
modified: '2026-12-25'
name: mindmap.io
nav: Providers
network: true
overview: 'mindmap.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Attachments API, Feedback API, Generation API, and 3 more. Tagged areas include Company, Mind Mapping, Artificial Intelligence, Productivity, and MCP.


  The mindmap.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mindmap.io''s developer surface includes changelog, API reference, authentication, engineering blog, pricing, support, FAQ, and 35 more developer resources.'
plans:
- name: mindmap.io Plans Pricing
  plan_count: 5
  slug: mindmap-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: mindmap.io Rate Limits
  slug: mindmap-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: mindmap.io API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 5
  slug: mindmap-io-rules
scopes:
- name: mindmap.io Scopes
  scope_count: 3
  slug: mindmap-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.7
      facet: regulatory
      mean: 15.1
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.5
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.0
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: mindmap.io Authentication
  slug: mindmap-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: mindmap.io Domain Security
  slug: mindmap-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: mindmap.io Vulnerability Disclosure
  slug: mindmap-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: mindmap-io-build-and-grow-map
  slug: mindmap-io-build-and-grow-map
  url: https://artifacts.apis.io/mindmap-io/skills/mindmap-io-build-and-grow-map.md
slug: mindmap-io
tags:
- Company
- Mind Mapping
- Artificial Intelligence
- Productivity
- MCP
- Agents
- Knowledge Management
website: https://mindmap.io/
---
