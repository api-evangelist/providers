---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Callin.io Agentic Access
  operation_count: 43
  slug: callin-io-agentic-access
  summary_line: 43 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server documented in callin.io/llms.txt that lets AI agents place, schedule and cancel calls, follow call status, read call history and transcripts, list agents and manage contacts. Protect
  name: Callin MCP Server
  slug: callin-mcp-server
- baseURL: https://api.callin.io/api
  baseurl_source: declared
  description: Create, retrieve, and update AI voice agents.
  name: Callin.io Agents API
  slug: callin-io-agents-api
- baseURL: https://api.callin.io/api
  baseurl_source: declared
  description: '...'
  name: Callin.io Campaigns API
  slug: callin-io-campaigns-api
- baseURL: https://api.callin.io/api
  baseurl_source: declared
  description: '...'
  name: Callin.io Contacts API
  slug: callin-io-contacts-api
- baseURL: https://api.callin.io/api
  baseurl_source: declared
  description: List and inspect call logs, transcripts, and conversation details.
  name: Callin.io Conversations API
  slug: callin-io-conversations-api
- baseURL: https://api.callin.io/api
  baseurl_source: declared
  description: Service availability check. No authentication required.
  name: Callin.io Health API
  slug: callin-io-health-api
- baseURL: https://api.callin.io/api
  baseurl_source: declared
  description: Verify which account is associated with the current API key.
  name: Callin.io Identity API
  slug: callin-io-identity-api
- baseURL: https://api.callin.io/api
  baseurl_source: declared
  description: Manage documents and groups that agents use during calls.
  name: Callin.io Knowledge Base API
  slug: callin-io-knowledge-base-api
- baseURL: https://api.callin.io/api
  baseurl_source: declared
  description: Create and configure WhatsApp chat agents, assign their WhatsApp number, and read their conversations and transcripts.
  name: Callin.io WhatsApp Agents API
  slug: callin-io-whatsapp-agents-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/callin-io/agentic-access/callin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/callin-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/callin-io/rate-limits/callin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/callin-io/plans/callin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callin-io/rules/callin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/callin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/callin-io/json-ld/callin-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/callin-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/callin-io/vocabulary/callin-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callin-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/callin-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/callin-io/data-model/callin-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callin-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/callin-io/conventions/callin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callin-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/callin-io/scopes/callin-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/callin-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/callin-io/lifecycle/callin-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/callin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callin-io/lifecycle/callin-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callin-io/errors/callin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/callin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/callin-io/conformance/callin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callin-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/callin-io/overlays/callin-io-agent-surfaces-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/callin-io-agent-surfaces-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/callin-io/llms/callin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callin-io-llms.txt
- group: other
  href: https://artifacts.apis.io/callin-io/a2a/callin-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/callin-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/callin-io/mcp/callin-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/callin-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/callin-io/mcp/callin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/callin-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/callin-io/well-known/callin-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/callin-io-security.txt
- group: agent
  href: https://artifacts.apis.io/callin-io/well-known/callin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/callin-io/hosts/callin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/callin-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/callin-io/integrations/callin-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/callin-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/callin-io/vendors/callin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/callin-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/callin-io/packages/callin-io-packages.yml
  title: ''
  type: SDKs
  url: packages/callin-io-packages.yml
- group: build
  href: https://artifacts.apis.io/callin-io/packages/callin-io-packages.yml
  title: ''
  type: Packages
  url: packages/callin-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/callin-io/authentication/callin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callin-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://callin.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://callin.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://support.callin.io/
- group: docs
  title: ''
  type: APIReference
  url: https://support.callin.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://support.callin.io/Create-AI-Agent/introduction
- group: operate
  title: ''
  type: Support
  url: https://callin.io/contact
- group: company
  title: ''
  type: Blog
  url: https://callin.io/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Callin-io
- group: commercial
  title: ''
  type: Pricing
  url: https://callin.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.callin.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callin.io/legal-pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callin.io/legal-pages/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://callin.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://callin.io/system-status
- group: auth
  href: https://artifacts.apis.io/callin-io/security/callin-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/callin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/callin-io/security/callin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callin-io-domain-security.yml
created: '2026-12-24'
description: Callin.io (operated by Replacing Humans LLC) is a white-label platform of AI phone assistants / voice agents that answer and place phone calls. Agencies, SaaS founders and CRM vendors can resell it under their own name, domain and plans. Use cases include real estate lead qualification, property management, healthcare appointment booking, IT support and smart-city / EV helplines. For developers it offers a REST API, SDKs and a remote MCP server (OAuth 2) that lets AI agents place, schedule and cancel calls, follow call status, read call history and transcripts, list agents and manage contacts.
image: https://callin.io/immagini/social.png
json_schemas:
- name: CreateAgentRequest
  property_count: 5
  slug: callin-io-create-agent-request
- name: CreateCampaignRequest
  property_count: 13
  slug: callin-io-create-campaign-request
- name: CreateWhatsAppAgentRequest
  property_count: 10
  slug: callin-io-create-whats-app-agent-request
- name: SuccessContactCsvVerifyResponse
  property_count: 3
  slug: callin-io-success-contact-csv-verify-response
- name: SuccessDocumentCreateFromFileResponse
  property_count: 2
  slug: callin-io-success-document-create-from-file-response
- name: UpdateWhatsAppAgentRequest
  property_count: 10
  slug: callin-io-update-whats-app-agent-request
jsonld:
- class_count: 87
  name: Callin Io Context
  property_count: 136
  slug: callin-io-context
layout: provider
mcp_servers:
- description: Access your Callin.io AI phone agents, call history and transcripts from any AI assistant.
  name: Callin.io MCP Server
  slug: io-callin-callin
modified: '2026-12-24'
name: Callin.io
nav: Providers
network: true
overview: 'Callin.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Campaigns API, Contacts API, and 6 more. Tagged areas include Company, AI Voice Agents, Voice AI, Telephony, and Phone Calls.


  The Callin.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Callin.io''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Callin.io Plans Pricing
  plan_count: 3
  slug: callin-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Callin.io Rate Limits
  slug: callin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Callin.io API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 12
  slug: callin-io-rules
scopes:
- name: Callin.io Scopes
  scope_count: 7
  slug: callin-io-scopes
  summary_line: 7 scopes
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.18
      facet: regulatory
      mean: 17.9
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.94
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 77.3
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Callin.io Authentication
  slug: callin-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Callin.io Domain Security
  slug: callin-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Callin.io Vulnerability Disclosure
  slug: callin-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: build-a-voice-agent-with-knowledge
  slug: callin-io-build-a-voice-agent-with-knowledge
  url: https://artifacts.apis.io/callin-io/skills/callin-io-build-a-voice-agent-with-knowledge.md
- name: review-calls-and-transcripts
  slug: callin-io-review-calls-and-transcripts
  url: https://artifacts.apis.io/callin-io/skills/callin-io-review-calls-and-transcripts.md
- name: run-an-outbound-call-campaign
  slug: callin-io-run-an-outbound-call-campaign
  url: https://artifacts.apis.io/callin-io/skills/callin-io-run-an-outbound-call-campaign.md
slug: callin-io
tags:
- Company
- AI Voice Agents
- Voice AI
- Telephony
- Phone Calls
- White Label
- Conversational AI
- MCP
website: https://callin.io/
---
