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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: NorthChain Agentic Access
  operation_count: 38
  slug: northchain-io-agentic-access
  summary_line: 38 operations · 26 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets an AI assistant prepare, send, follow and finish signature documents on behalf of a person, authorised through OAuth (or an API key header). Agents cannot a
  name: NorthChain MCP Server
  slug: northchain-mcp
- baseURL: https://northchain.io
  baseurl_source: declared
  description: The Branding API from NorthChain, for branding.
  name: NorthChain Branding API
  slug: northchain-io-branding-api
- baseURL: https://northchain.io
  baseurl_source: declared
  description: The Documents API from NorthChain, for documents.
  name: NorthChain Documents API
  slug: northchain-io-documents-api
- baseURL: https://northchain.io
  baseurl_source: declared
  description: The Packets API from NorthChain, for packets.
  name: NorthChain Packets API
  slug: northchain-io-packets-api
- baseURL: https://northchain.io
  baseurl_source: declared
  description: The Seal Keys API from NorthChain, for seal keys.
  name: NorthChain Seal Keys API
  slug: northchain-io-seal-keys-api
- baseURL: https://northchain.io
  baseurl_source: declared
  description: The Templates API from NorthChain, for templates.
  name: NorthChain Templates API
  slug: northchain-io-templates-api
- baseURL: https://northchain.io
  baseurl_source: declared
  description: The Verify API from NorthChain, for verify.
  name: NorthChain Verify API
  slug: northchain-io-verify-api
- baseURL: https://northchain.io
  baseurl_source: declared
  description: The Webhooks API from NorthChain, for webhooks.
  name: NorthChain Webhooks API
  slug: northchain-io-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Northchain Io Webhooks
  slug: northchain-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/northchain-io/agentic-access/northchain-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/northchain-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/northchain-io/rate-limits/northchain-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/northchain-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/northchain-io/plans/northchain-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/northchain-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/rules/northchain-io-rules.yml
  title: ''
  type: Spectral
  url: rules/northchain-io-rules.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/json-ld/northchain-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/northchain-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/northchain-io/vocabulary/northchain-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/northchain-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/asyncapi/northchain-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/northchain-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/data-model/northchain-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/northchain-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/conventions/northchain-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/northchain-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/conventions/northchain-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/northchain-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/northchain-io/sandbox/northchain-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/northchain-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/lifecycle/northchain-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/northchain-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/errors/northchain-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/northchain-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/errors/northchain-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/northchain-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/northchain-io/conformance/northchain-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/northchain-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/northchain-io/llms/northchain-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northchain-io-llms.txt
- group: build
  href: https://artifacts.apis.io/northchain-io/mcp/northchain-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/northchain-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/northchain-io/mcp/northchain-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/northchain-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/northchain-io/well-known/northchain-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northchain-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/northchain-io/hosts/northchain-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/northchain-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/northchain-io/integrations/northchain-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/northchain-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/northchain-io/authentication/northchain-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/northchain-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/northchain-io/security/northchain-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northchain-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://northchain.io/
- group: docs
  title: ''
  type: Documentation
  url: https://northchain.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://northchain.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://northchain.io/docs/api
- group: start
  title: ''
  type: Login
  url: https://northchain.io/login
- group: start
  title: ''
  type: SignUp
  url: https://northchain.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://northchain.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://northchain.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://northchain.io/#pricing
- group: other
  title: ''
  type: DataResidency
  url: https://northchain.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://northchain.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://northchain.io/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://northchain.io/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://northchain.io/dpa
created: '2026-12-25'
description: NorthChain is a European electronic document signing service built so that AI agents can prepare and send PDFs for signature while people approve and sign. Agents create drafts, add signers, approvers and observers, and ask to send; a person in the organisation approves before anything goes out, signers confirm with an emailed one-time code (Swedish BankID is coming), and the finished PDF is sealed to PAdES-B-LTA with an embedded audit trail and a second ML-DSA post-quantum signature. It offers a REST API with an OpenAPI 3.1 contract, signed webhooks, and a remote OAuth-protected MCP server. Data is stored in the EU. NorthChain is operated by a Swedish sole proprietorship based in Gothenburg.
image: https://northchain.io/apple-icon.png
json_schemas:
- name: BrandingInput
  property_count: 7
  slug: northchain-io-branding-input
- name: CreateDocument
  property_count: 9
  slug: northchain-io-create-document
- name: Document
  property_count: 32
  slug: northchain-io-document
- name: Packet
  property_count: 12
  slug: northchain-io-packet
- name: SignerInput
  property_count: 6
  slug: northchain-io-signer-input
- name: Template
  property_count: 12
  slug: northchain-io-template
jsonld:
- class_count: 10
  name: Northchain Io Context
  property_count: 63
  slug: northchain-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at northchain.io over streamable HTTP requiring OAuth; 31 tools listed.
  name: NorthChain MCP Server
  slug: io-northchain-signing
modified: '2026-12-25'
name: NorthChain
nav: Providers
network: true
overview: 'NorthChain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Branding API, Documents API, Packets API, and 5 more. Tagged areas include E-Signature, eIDAS, PDF, AI Agents, and MCP.


  The NorthChain catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NorthChain''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, signup flow, pricing, and 30 more developer resources.'
plans:
- name: NorthChain Plans Pricing
  plan_count: 2
  slug: northchain-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: NorthChain Rate Limits
  slug: northchain-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: NorthChain API Rules
  rule_count: 48
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 10
  slug: northchain-io-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.85
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 78.9
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NorthChain Authentication
  slug: northchain-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NorthChain Domain Security
  slug: northchain-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: northchain-io
tags:
- E-Signature
- eIDAS
- PDF
- AI Agents
- MCP
- BankID
- Sweden
- Webhook
website: https://northchain.io/
---
