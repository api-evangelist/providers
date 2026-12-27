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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: CosVoice Agentic Access
  operation_count: 20
  slug: cosvoice-com-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- description: Remote MCP server documented in llms.txt at https://cosvoice.com/mcp, connected by URL with OAuth 2.1 (PKCE, dynamic client registration) or Authorization Bearer with a line API key, giving an agent p
  name: CosVoice MCP Server
  slug: cosvoice-mcp-server
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The Activity API from CosVoice — 1 operation(s) for activity.
  name: CosVoice Activity API
  slug: cosvoice-com-activity-api
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The Calls API from CosVoice — 3 operation(s) for calls.
  name: CosVoice Calls API
  slug: cosvoice-com-calls-api
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The Contacts API from CosVoice — 2 operation(s) for contacts.
  name: CosVoice Contacts API
  slug: cosvoice-com-contacts-api
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The Emails API from CosVoice — 3 operation(s) for emails.
  name: CosVoice Emails API
  slug: cosvoice-com-emails-api
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The History API from CosVoice — 1 operation(s) for history.
  name: CosVoice History API
  slug: cosvoice-com-history-api
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The Line API from CosVoice — 1 operation(s) for line.
  name: CosVoice Line API
  slug: cosvoice-com-line-api
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The Messages API from CosVoice — 1 operation(s) for messages.
  name: CosVoice Messages API
  slug: cosvoice-com-messages-api
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The Reservations API from CosVoice — 1 operation(s) for reservations.
  name: CosVoice Reservations API
  slug: cosvoice-com-reservations-api
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The Settings API from CosVoice — 1 operation(s) for settings.
  name: CosVoice Settings API
  slug: cosvoice-com-settings-api
- baseURL: https://cosvoice.com/api/v1
  baseurl_source: declared
  description: The Webhook API from CosVoice — 1 operation(s) for webhook.
  name: CosVoice Webhook API
  slug: cosvoice-com-webhook-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/cosvoice-com/capabilities/cosvoice-com-capability-edges.yml
  title: CosVoice Business Capability Map
  type: CapabilityMap
  url: capabilities/cosvoice-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cosvoice-com/agentic-access/cosvoice-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cosvoice-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cosvoice-com/rate-limits/cosvoice-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cosvoice-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cosvoice-com/plans/cosvoice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cosvoice-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cosvoice-com/rules/cosvoice-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cosvoice-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cosvoice-com/json-ld/cosvoice-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cosvoice-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cosvoice-com/vocabulary/cosvoice-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cosvoice-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cosvoice-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cosvoice-com/data-model/cosvoice-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cosvoice-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cosvoice-com/conventions/cosvoice-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cosvoice-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://cosvoice.com/terms
- group: operate
  href: https://artifacts.apis.io/cosvoice-com/lifecycle/cosvoice-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cosvoice-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cosvoice-com/lifecycle/cosvoice-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cosvoice-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cosvoice-com/errors/cosvoice-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cosvoice-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cosvoice-com/conformance/cosvoice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cosvoice-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cosvoice-com/overlays/cosvoice-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cosvoice-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cosvoice-com/llms/cosvoice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cosvoice-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cosvoice-com/mcp/cosvoice-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cosvoice-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cosvoice-com/mcp/cosvoice-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cosvoice-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cosvoice-com/well-known/cosvoice-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cosvoice-com-security.txt
- group: agent
  href: https://artifacts.apis.io/cosvoice-com/well-known/cosvoice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cosvoice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cosvoice-com/hosts/cosvoice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cosvoice-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cosvoice-com/integrations/cosvoice-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cosvoice-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cosvoice-com/vendors/cosvoice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cosvoice-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://cosvoice.com/blog/approved-and-vip-callers-setup
- group: auth
  href: https://artifacts.apis.io/cosvoice-com/authentication/cosvoice-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cosvoice-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cosvoice-com/security/cosvoice-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cosvoice-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cosvoice-com/security/cosvoice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosvoice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cosvoice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cosvoice.com/docs
- group: company
  title: ''
  type: Blog
  url: https://cosvoice.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cosvoice.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://cosvoice.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://cosvoice.com/faq
- group: build
  title: ''
  type: Integrations
  url: https://cosvoice.com/integrations
- group: start
  title: ''
  type: SignUp
  url: https://cosvoice.com/signup?plan=trial
- group: start
  title: ''
  type: Login
  url: https://cosvoice.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cosvoice.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cosvoice.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://cosvoice.com/trust
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cosvoice.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cosvoice-com/terms/cosvoice-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cosvoice-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cosvoice-com/privacy/cosvoice-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cosvoice-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cosvoice-com/eligibility/cosvoice-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cosvoice-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cosvoice-com/ai-preferences/cosvoice-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cosvoice-com-ai-preferences.yml
created: '2026-11-04'
description: CosVoice (a MimesisIQ LLC project) gives the AI assistant a person already uses (Grok Bot, ChatGPT, Claude, OpenAI dots, Cursor or any MCP-capable agent) a real phone number in the owner's area code and its own email address. The line answers inbound calls as the assistant, places outbound calls to restaurants, contractors and offices on the owner's behalf, transcribes every call and emails a written summary. It also serves small businesses as an AI receptionist and voicemail replacement, and exposes a documented REST API (OpenAPI at cosvoice.com/openapi.json), an MCP endpoint, webhooks and an llms.txt for agents. Plans start at $29 a month after a 7-day trial.
image: https://cosvoice.com/og.jpg?v=5
json_schemas:
- name: Call
  property_count: 12
  slug: cosvoice-com-call
jsonld:
- class_count: 2
  name: Cosvoice Com Context
  property_count: 13
  slug: cosvoice-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at cosvoice.com requiring OAuth; 27 tools listed.
  name: CosVoice MCP Server
  slug: cosvoice-mcp-server
modified: '2026-11-04'
name: CosVoice
nav: Providers
network: true
overview: 'CosVoice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Activity API, Calls API, Contacts API, and 8 more. Tagged areas include Company, AI Agents, Voice, Telephony, and Phone Numbers.


  The CosVoice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CosVoice''s developer surface includes getting-started guide, authentication, documentation, engineering blog, pricing, support, FAQ, and 38 more developer resources.'
plans:
- name: CosVoice Plans Pricing
  plan_count: 4
  slug: cosvoice-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: CosVoice Rate Limits
  slug: cosvoice-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: CosVoice API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: cosvoice-com-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.46
  coverage:
    artifact_dirs: 34
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 64.3
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 35.7
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CosVoice Authentication
  slug: cosvoice-com-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: CosVoice Domain Security
  slug: cosvoice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CosVoice Vulnerability Disclosure
  slug: cosvoice-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: cosvoice-book-reservation
  slug: cosvoice-com-book-reservation
  url: https://artifacts.apis.io/cosvoice-com/skills/cosvoice-com-book-reservation.md
- name: cosvoice-catch-up
  slug: cosvoice-com-catch-up
  url: https://artifacts.apis.io/cosvoice-com/skills/cosvoice-com-catch-up.md
- name: cosvoice-configure-line
  slug: cosvoice-com-configure-line
  url: https://artifacts.apis.io/cosvoice-com/skills/cosvoice-com-configure-line.md
- name: cosvoice-place-call
  slug: cosvoice-com-place-call
  url: https://artifacts.apis.io/cosvoice-com/skills/cosvoice-com-place-call.md
- name: cosvoice
  slug: cosvoice-com-provider-skill
  url: https://artifacts.apis.io/cosvoice-com/skills/cosvoice-com-provider-skill.md
slug: cosvoice-com
tags:
- Company
- AI Agents
- Voice
- Telephony
- Phone Numbers
- AI Receptionist
- Call Transcription
- MCP
- Small Business
website: https://cosvoice.com/
---
