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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 3
  name: bubblio-dev Agentic Access
  operation_count: 27
  slug: bubblio-dev-agentic-access
  summary_line: 27 operations · 15 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.bubblio.dev
  baseurl_source: declared
  description: Managed agent keys — minted by the platform's server for its signed-in users.
  name: bubblio-dev Agent Keys API
  phrasing_intents:
  - id: mintAgentKey
    intent: Mint a managed agent key
    question: How do I mint a managed agent key for a user?
  - id: listAgentKeys
    intent: List my managed agent keys
    question: Which agent keys does my account manage?
  - id: revokeAgentKey
    intent: Revoke a managed agent key
    question: How do I revoke an agent key my agent uses?
  - id: postConnectGrant
    intent: Connect a minted key to a waiting grant
    question: How do I connect a freshly minted agent key to a waiting phone-connect grant?
  phrasing_ops: 4
  slug: bubblio-dev-agent-keys-api
- baseURL: https://api.bubblio.dev
  baseurl_source: declared
  description: The phone-first consent pages' API (bubblio.dev/a/{id} and /approvals).
  name: bubblio-dev Approvals API
  phrasing_intents:
  - id: getApproval
    intent: Read the facts of an approval
    question: What terms and mandate context does a pending approval carry?
  - id: postApprovalOptions
    intent: Mint WebAuthn options for an approval
    question: How do I start a WebAuthn ceremony for an approval?
  - id: postApprovalApprove
    intent: Approve an approval with a WebAuthn signature
    question: How do I approve an approval with my passkey?
  - id: postApprovalDecline
    intent: Decline an approval
    question: Can I decline an approval without a ceremony?
  - id: postSessionOptions
    intent: Mint a sign-in challenge for the management surface
    question: How do I sign in to the management surface with a passkey?
  - id: postSession
    intent: Sign in to the management surface
    question: How do I sign in to the management surface with my WebAuthn credential?
  - id: getMine
    intent: List my approvals and mandates
    question: What approvals and mandates has my passkey approved?
  - id: postRevokeApproval
    intent: Revoke an approved connection
    question: How do I revoke an approved connection?
  phrasing_ops: 9
  slug: bubblio-dev-approvals-api
- baseURL: https://api.bubblio.dev
  baseurl_source: declared
  conformant_ops: 4
  description: Credential-free discovery — directory, manifests, llms.txt signposts.
  name: bubblio-dev Discovery API
  phrasing_intents:
  - id: getDirectory
    intent: List every open door
    question: Which doors are open and listed in the directory?
  - id: getAgentFeed
    intent: Get the agent feed of listed doors
    question: Can I get a feed of listed doors for a crawler without an MCP client?
  - id: resolveDomain
    intent: Find the door behind a domain
    question: Which door is behind a domain I know?
  - id: getHubManifest
    intent: Get the hub manifest
    question: What does the hub manifest contain?
  - id: getHubLlmsTxt
    intent: Get the hub's plain-text signpost
    question: Where is the hub's plain-text signpost?
  - id: getDoorManifest
    intent: Get a door's manifest
    question: What does a door's manifest say about its capabilities and pricing?
  - id: getDoorLlmsTxt
    intent: Get a door's plain-text signpost
    question: Where is a door's plain-text signpost?
  phrasing_ops: 7
  slug: bubblio-dev-discovery-api
- baseURL: https://api.bubblio.dev
  baseurl_source: declared
  description: 'The MCP endpoints. Minimal, hand-rolled, STATELESS Streamable-HTTP servers: POST one JSON-RPC 2.0 message per request, receive one `application/json` response (legal per the MCP spec — no SSE, no sess'
  name: bubblio-dev MCP API
  phrasing_intents:
  - id: getHubMcp
    intent: Read the hub's MCP state
    question: What does the hub MCP endpoint return when I GET it?
  - id: postHubMcp
    intent: Send an MCP message to the hub
    question: How do I send a JSON-RPC 2.0 message to the hub?
  - id: getDoorMcp
    intent: Read a door's MCP state
    question: What does the door's MCP endpoint return when I GET it?
  - id: postDoorMcp
    intent: Send an MCP message to a door
    question: How do I send a JSON-RPC 2.0 message to a door?
  phrasing_ops: 4
  slug: bubblio-dev-mcp-api
- baseURL: https://api.bubblio.dev
  baseurl_source: declared
  description: Signed platform → Bubblio pushes (late results, payment-link settlements).
  name: bubblio-dev Platform Push API
  phrasing_intents:
  - id: pushDoorResult
    intent: Push a late result onto a quote
    question: Can I push a result onto a quote after the callback window expired?
  - id: resumePaidQuote
    intent: Mark a quote's payment settled
    question: How do I mark a quote's payment as settled?
  phrasing_ops: 2
  slug: bubblio-dev-platform-push-api
- baseURL: https://api.bubblio.dev
  baseurl_source: declared
  description: The code-declared action registry sync (shapes only, never policy).
  name: bubblio-dev Platform Sync API
  phrasing_intents:
  - id: syncDoorActions
    intent: Push declared door actions to the platform
    question: How do I sync the actions my agent door declares?
  phrasing_ops: 1
  slug: bubblio-dev-platform-sync-api
artifact_total: 23
asyncapis:
- description: ''
  name: Bubblio Dev Webhooks
  slug: bubblio-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bubblio-dev/capabilities/bubblio-dev-capability-edges.yml
  title: bubblio-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/bubblio-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bubblio-dev/agentic-access/bubblio-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bubblio-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bubblio-dev/rules/bubblio-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/bubblio-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/bubblio-dev/json-ld/bubblio-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bubblio-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/bubblio-dev/vocabulary/bubblio-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bubblio-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bubblio-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bubblio-dev/asyncapi/bubblio-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bubblio-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bubblio-dev/data-model/bubblio-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bubblio-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bubblio-dev/changelog/bubblio-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bubblio-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/bubblio-dev/authentication/bubblio-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bubblio-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/bubblio-dev/errors/bubblio-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bubblio-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bubblio-dev/conformance/bubblio-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bubblio-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bubblio-dev/llms/bubblio-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bubblio-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/bubblio-dev/mcp/bubblio-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bubblio-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bubblio-dev/mcp/bubblio-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bubblio-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/bubblio-dev/hosts/bubblio-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bubblio-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/bubblio-dev/vendors/bubblio-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bubblio-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bubblio.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://bubblio.dev/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bubblio.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://bubblio.dev/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://bubblio.dev/docs/api
- group: auth
  href: https://artifacts.apis.io/bubblio-dev/security/bubblio-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bubblio-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bubblio.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://bubblio.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://bubblio.dev/blog
- group: start
  title: ''
  type: SignUp
  url: https://bubblio.dev/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://bubblio.dev/docs
- group: commercial
  href: https://artifacts.apis.io/bubblio-dev/terms/bubblio-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bubblio-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bubblio-dev/privacy/bubblio-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bubblio-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bubblio-dev/eligibility/bubblio-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bubblio-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bubblio-dev/ai-preferences/bubblio-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bubblio-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bubblio-dev/data-license/bubblio-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bubblio-dev-data-license.yml
created: '2026-10-29'
description: Bubblio provides an AI‑agent gateway that lets agents discover, negotiate, and pay for services on your platform with human‑approved consent. It includes a public directory, passkey‑based consent flow, exact‑once Stripe payments, tiered free and pro plans, and a machine‑readable llms.txt summary. The API hub is reachable at https://api.bubblio.dev/agent/hub/mcp, and the platform emphasizes transparent pricing and honest accounting.
image: https://bubblio.dev/opengraph-image.png?321b57904a27d711
json_schemas:
- name: AgentKeyInfo
  property_count: 7
  slug: bubblio-dev-agent-key-info
- name: ApprovalId
  property_count: 0
  slug: bubblio-dev-approval-id
- name: DoorId
  property_count: 0
  slug: bubblio-dev-door-id
- name: JsonRpcRequest
  property_count: 4
  slug: bubblio-dev-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: bubblio-dev-json-rpc-response
- name: PaymentSummary
  property_count: 4
  slug: bubblio-dev-payment-summary
- name: QuoteId
  property_count: 0
  slug: bubblio-dev-quote-id
jsonld:
- class_count: 9
  name: Bubblio Dev Context
  property_count: 49
  slug: bubblio-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.bubblio.dev.
  name: bubblio-dev MCP Server
  slug: bubblio-dev-mcp-yml
modified: '2026-10-29'
name: bubblio-dev
nav: Providers
network: true
overview: 'bubblio-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agent Keys API, Approvals API, Discovery API, and 3 more. Tagged areas include Artificial Intelligence, Payments, Automation, Platform, and Agents.


  The bubblio-dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  bubblio-dev''s developer surface includes changelog, authentication, API reference, documentation, engineering blog, signup flow, getting-started guide, and 26 more developer resources.'
plans:
- name: bubblio-dev Plans Pricing
  plan_count: 0
  slug: bubblio-dev-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: bubblio-dev Rate Limits
  slug: bubblio-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: bubblio-dev API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 2
  slug: bubblio-dev-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.79
  coverage:
    artifact_dirs: 44
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bubblio-dev/bubblio-dev-2026-11-03T122722.png
security:
- kind: authentication
  name: bubblio-dev Authentication
  slug: bubblio-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: bubblio-dev Domain Security
  slug: bubblio-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: discover-doors
  slug: bubblio-dev-discover-doors
  url: https://artifacts.apis.io/bubblio-dev/skills/bubblio-dev-discover-doors.md
slug: bubblio-dev
tags:
- Artificial Intelligence
- Payments
- Automation
- Platform
- Agents
website: https://bubblio.dev/
---
