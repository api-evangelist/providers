---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: kaiv-ai Agentic Access
  operation_count: 31
  slug: kaiv-ai-agentic-access
  summary_line: 31 operations · 22 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kaiv.ai/api/bridge/v1
  baseurl_source: declared
  description: Who the key belongs to, and signing out.
  name: kaiv-ai Account API
  phrasing_intents:
  - id: whoami
    intent: Check which workspace a management key belongs to
    question: Which workspace and person is my management key signed in as?
  - id: signOut
    intent: Revoke the management key I'm sending
    question: How do I sign out of the bridge console on this machine?
  phrasing_ops: 2
  slug: kaiv-ai-account-api
- baseURL: https://api.kaiv.ai/api/bridge/v1
  baseurl_source: declared
  description: Tool-call records and usage figures.
  name: kaiv-ai Activity API
  phrasing_intents:
  - id: listToolCalls
    intent: List tool calls made to the bridge
    question: Which tools has the bridge called, and how long did each take?
  - id: getMetrics
    intent: Get tool-call usage metrics
    question: How many tool calls has the bridge made over a time range?
  phrasing_ops: 2
  slug: kaiv-ai-activity-api
- baseURL: https://api.kaiv.ai/api/bridge/v1
  baseurl_source: declared
  description: Tool changes found when a source is read again, held until they are accepted.
  name: kaiv-ai Changes API
  phrasing_intents:
  - id: listRevisions
    intent: List a server's tool changes
    question: What tool changes have been made to my MCP server?
  - id: promoteRevision
    intent: Accept a held tool change
    question: How do I make a held tool change live for AI clients?
  - id: rejectRevision
    intent: Reject a held tool change
    question: Can I turn down a pending tool change and keep the current tools?
  - id: setAutoPromote
    intent: Auto-accept or hold tool changes
    question: Can I have pending tool changes accepted automatically?
  phrasing_ops: 4
  slug: kaiv-ai-changes-api
- baseURL: https://api.kaiv.ai/api/bridge/v1
  baseurl_source: declared
  description: The credential Bridge sends to your API or MCP server. Stored encrypted, never shown to an AI client.
  name: kaiv-ai Credentials API
  phrasing_intents:
  - id: setServerCredential
    intent: Save or clear the credential sent to an MCP server
    question: How do I send my API key to an MCP server so it can call my API?
  - id: testServerCredential
    intent: Test the credential stored for an MCP server
    question: Can I check that the credential saved for an MCP server actually works?
  phrasing_ops: 2
  slug: kaiv-ai-credentials-api
- baseURL: https://api.kaiv.ai/api/bridge/v1
  baseurl_source: declared
  description: A server that makes uploaded documents searchable.
  name: kaiv-ai Documents API
  phrasing_intents:
  - id: createDocumentsServer
    intent: Create a documents server
    question: How do I get a new documents server up and running?
  - id: listDocuments
    intent: List documents on a documents server
    question: Which documents are queued, being read, ready or failed on my documents server?
  - id: uploadDocument
    intent: Upload a document to a documents server
    question: How do I add a PDF or Word document to a documents server?
  phrasing_ops: 3
  slug: kaiv-ai-documents-api
- baseURL: https://api.kaiv.ai/api/bridge/v1
  baseurl_source: declared
  description: Gateway keys for AI clients that use a key instead of signing in.
  name: kaiv-ai Keys API
  phrasing_intents:
  - id: listKeys
    intent: List the workspace's keys
    question: Which keys exist in my workspace?
  - id: createGatewayKey
    intent: Create a gateway key for an AI client
    question: How do I give an AI client a key to call my MCP servers?
  - id: revokeKey
    intent: Revoke a key
    question: How do I immediately stop an AI client from calling my MCP servers?
  phrasing_ops: 3
  slug: kaiv-ai-keys-api
- baseURL: https://api.kaiv.ai/api/bridge/v1
  baseurl_source: declared
  description: A trial MCP server from a public spec, with no account.
  name: kaiv-ai No account API
  phrasing_intents:
  - id: createTrialServer
    intent: Create a trial MCP server from an OpenAPI spec
    question: Can I get a live MCP server for an OpenAPI spec without signing up?
  phrasing_ops: 1
  slug: kaiv-ai-no-account-api
- baseURL: https://api.kaiv.ai/api/bridge/v1
  baseurl_source: declared
  description: Rules for which tools a key may call.
  name: kaiv-ai Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List access control policies
    question: Which policies are defined for my MCP server?
  - id: createPolicy
    intent: Create an access control policy
    question: How do I deny a tool call for certain argument values?
  phrasing_ops: 2
  slug: kaiv-ai-policies-api
- baseURL: https://api.kaiv.ai/api/bridge/v1
  baseurl_source: declared
  description: Create a managed MCP server from a source, choose its tools and publish it.
  name: kaiv-ai Servers API
  phrasing_intents:
  - id: listServers
    intent: List MCP servers in the workspace
    question: Which MCP servers have I created in my workspace?
  - id: createServer
    intent: Create an MCP server from an API or database
    question: How do I turn an OpenAPI spec into an MCP server?
  - id: getServer
    intent: Get an MCP server and its tools
    question: What tools does a particular MCP server expose?
  - id: deleteServer
    intent: Delete an MCP server
    question: How do I delete an MCP server I no longer need?
  - id: replaceSpec
    intent: Replace the OpenAPI spec of a server
    question: Can I swap the OpenAPI spec a server was created from?
  - id: introspectServer
    intent: Read a server's source and register its tools
    question: How does a server learn what tools it exposes?
  - id: setDatabaseTls
    intent: Set a database's certificate verification mode
    question: How do I connect to a database without verifying its certificate?
  - id: setApiBase
    intent: Change the API address a server calls
    question: Can I point an MCP server at a different API host?
  phrasing_ops: 12
  slug: kaiv-ai-servers-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/kaiv-ai/capabilities/kaiv-ai-capability-edges.yml
  title: kaiv-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/kaiv-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kaiv-ai/mcp/kaiv-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/kaiv-ai-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kaiv-ai/agentic-access/kaiv-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kaiv-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kaiv-ai/rules/kaiv-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kaiv-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kaiv-ai/json-ld/kaiv-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kaiv-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kaiv-ai/vocabulary/kaiv-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kaiv-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kaiv-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kaiv-ai/data-model/kaiv-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kaiv-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/kaiv-ai/errors/kaiv-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaiv-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kaiv-ai/conformance/kaiv-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaiv-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kaiv-ai/llms/kaiv-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaiv-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/kaiv-ai/well-known/kaiv-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kaiv-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/kaiv-ai/well-known/kaiv-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kaiv-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/kaiv-ai/well-known/kaiv-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaiv-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaiv-ai/hosts/kaiv-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaiv-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaiv-ai/vendors/kaiv-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaiv-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://kaiv.ai/bridge/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://kaiv.ai/bridge/changelog
- group: auth
  href: https://artifacts.apis.io/kaiv-ai/security/kaiv-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kaiv-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kaiv-ai/security/kaiv-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaiv-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaiv.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kaiv.ai/bridge
- group: docs
  title: ''
  type: Documentation
  url: https://kaiv.ai/bridge/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kaiv.ai/bridge/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://kaiv.ai/bridge/docs/connect-a-client
- group: operate
  title: ''
  type: Support
  url: https://kaiv.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://kaiv.ai/bridge/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.kaiv.ai/bridge/auth?mode=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kaiv.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaiv.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/kaiv-ai/terms/kaiv-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kaiv-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kaiv-ai/privacy/kaiv-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kaiv-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kaiv-ai/eligibility/kaiv-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kaiv-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kaiv-ai/ai-preferences/kaiv-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kaiv-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kaiv-ai/data-license/kaiv-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kaiv-ai-data-license.yml
created: '2026-10-29'
description: 'Kaiva is an AI infrastructure company. We build the foundation that connects agents to the tools and data people already depend on. Bridge is our lead product: a managed MCP platform you can start using today. Our background in enterprise transformation informs the problems we choose to solve. We focus on making infrastructure for useful AI accessible to every builder, supporting developers, startups, and teams extending AI into existing business systems.'
image: https://kaiv.ai/animations/kaiva-ai-infra-poster.webp
json_schemas:
- name: Credential
  property_count: 0
  slug: kaiv-ai-credential
- name: Server
  property_count: 5
  slug: kaiv-ai-server
- name: Tool
  property_count: 6
  slug: kaiv-ai-tool
jsonld:
- class_count: 3
  name: Kaiv Ai Context
  property_count: 11
  slug: kaiv-ai-context
layout: provider
modified: '2026-10-29'
name: kaiv-ai
nav: Providers
network: true
overview: 'kaiv-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Activity API, Changes API, and 6 more. Tagged areas include Artificial Intelligence, Infrastructure, MCP, Bridge, and Enterprise.


  The kaiv-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  kaiv-ai''s developer surface includes changelog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 28 more developer resources.'
plans:
- name: kaiv-ai Plans Pricing
  plan_count: 0
  slug: kaiv-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: kaiv-ai Rate Limits
  slug: kaiv-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: kaiv-ai API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 2
  slug: kaiv-ai-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.52
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 48.1
    discoverability: 85.0
    operational_transparency: 23.8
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
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kaiv-ai/kaiv-ai-2026-11-03T134259.png
security:
- kind: authentication
  name: kaiv-ai Authentication
  slug: kaiv-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: kaiv-ai Domain Security
  slug: kaiv-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: kaiv-ai Vulnerability Disclosure
  slug: kaiv-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: create-server
  slug: kaiv-ai-create-server
  url: https://artifacts.apis.io/kaiv-ai/skills/kaiv-ai-create-server.md
- name: invoke-tool
  slug: kaiv-ai-invoke-tool
  url: https://artifacts.apis.io/kaiv-ai/skills/kaiv-ai-invoke-tool.md
- name: publish-server
  slug: kaiv-ai-publish-server
  url: https://artifacts.apis.io/kaiv-ai/skills/kaiv-ai-publish-server.md
slug: kaiv-ai
tags:
- Artificial Intelligence
- Infrastructure
- MCP
- Bridge
- Enterprise
- Developer Tools
website: https://kaiv.ai/
---
