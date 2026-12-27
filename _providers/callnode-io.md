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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: CallNode Agentic Access
  operation_count: 39
  slug: callnode-io-agentic-access
  summary_line: 39 operations · 19 acting
api_count: 2
apis:
- baseURL: https://api.callnode.io
  baseurl_source: declared
  description: Read-only records of calls on your numbers — inbound and outbound, with timings, status, end reason, and the SIP-level hangup cause.
  name: CallNode Call Records API
  slug: callnode-io-call-records-api
- baseURL: https://api.callnode.io
  baseurl_source: declared
  description: 'Programmable email: verify a sending domain you control, send transactional email from any address on it, list messages, and receive delivery events (delivered, delayed, bounced, complained, failed) s'
  name: CallNode Email API
  slug: callnode-io-email-api
- baseURL: https://api.callnode.io
  baseurl_source: declared
  description: 'Hosted fax: send a PDF or TIFF as a fax, list and retrieve faxes sent and received on your numbers, download the document, delete it. Billed per page for the pages actually transmitted; documents are '
  name: CallNode Faxes API
  slug: callnode-io-faxes-api
- baseURL: https://api.callnode.io
  baseurl_source: declared
  description: Send and retrieve SMS/MMS messages.
  name: CallNode Messaging API
  slug: callnode-io-messaging-api
- baseURL: https://api.callnode.io
  baseurl_source: declared
  description: Originate, retrieve, list, and cancel outbound voice calls.
  name: CallNode Outbound Calls API
  slug: callnode-io-outbound-calls-api
- baseURL: https://api.callnode.io
  baseurl_source: declared
  description: Search inventory, purchase numbers, provision webhooks, and release numbers.
  name: CallNode Phone Numbers API
  slug: callnode-io-phone-numbers-api
- baseURL: https://api.callnode.io
  baseurl_source: declared
  description: Create, list, update, and delete saved SIP trunks (egress BYOC + ingress).
  name: CallNode SIP Trunks API
  slug: callnode-io-sip-trunks-api
- baseURL: https://api.callnode.io
  baseurl_source: declared
  description: Wholesale (SBC-as-a-Service) DID ordering — US and international numbers delivered straight to your SIP endpoint. Requires wholesale to be active on your account and completed business verification; e
  name: CallNode Wholesale API
  slug: callnode-io-wholesale-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/callnode-io/capabilities/callnode-io-capability-edges.yml
  title: CallNode Business Capability Map
  type: CapabilityMap
  url: capabilities/callnode-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/callnode-io/agentic-access/callnode-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/callnode-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/callnode-io/rate-limits/callnode-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callnode-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/callnode-io/plans/callnode-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callnode-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callnode-io/rules/callnode-io-rules.yml
  title: ''
  type: Spectral
  url: rules/callnode-io-rules.yml
- group: design
  href: https://artifacts.apis.io/callnode-io/json-ld/callnode-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/callnode-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/callnode-io/vocabulary/callnode-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callnode-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/callnode-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/callnode-io/data-model/callnode-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callnode-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/callnode-io/components/callnode-io-components.yml
  title: ''
  type: Components
  url: components/callnode-io-components.yml
- group: operate
  href: https://artifacts.apis.io/callnode-io/changelog/callnode-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/callnode-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/callnode-io/conventions/callnode-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/callnode-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/callnode-io/conventions/callnode-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callnode-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/callnode-io/sandbox/callnode-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/callnode-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://callnode.io/security
- group: operate
  href: https://artifacts.apis.io/callnode-io/lifecycle/callnode-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/callnode-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callnode-io/lifecycle/callnode-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callnode-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callnode-io/errors/callnode-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/callnode-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/callnode-io/conformance/callnode-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callnode-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/callnode-io/overlays/callnode-io-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/callnode-io-mcp-overlay.yaml
- group: build
  href: https://artifacts.apis.io/callnode-io/mcp/callnode-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/callnode-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/callnode-io/mcp/callnode-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/callnode-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/callnode-io/well-known/callnode-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/callnode-io-security.txt
- group: auth
  href: https://artifacts.apis.io/callnode-io/well-known/callnode-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/callnode-io-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/callnode-io/well-known/callnode-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callnode-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/callnode-io/hosts/callnode-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callnode-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/callnode-io/integrations/callnode-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/callnode-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/callnode-io/vendors/callnode-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callnode-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/callnode-io/packages/callnode-io-packages.yml
  title: ''
  type: SDKs
  url: packages/callnode-io-packages.yml
- group: build
  href: https://artifacts.apis.io/callnode-io/packages/callnode-io-packages.yml
  title: ''
  type: Packages
  url: packages/callnode-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/callnode-io/authentication/callnode-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callnode-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://callnode.io/
- group: auth
  href: https://artifacts.apis.io/callnode-io/security/callnode-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/callnode-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/callnode-io/security/callnode-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/callnode-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/callnode-io/security/callnode-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callnode-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://callnode.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://callnode.io/docs/outbound-calls
- group: start
  title: ''
  type: GettingStarted
  url: https://callnode.io/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://callnode.io/docs/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://callnode.io/docs/roadmap
- group: start
  title: ''
  type: Sandbox
  url: https://callnode.io/docs/test-mode
- group: commercial
  title: ''
  type: Pricing
  url: https://callnode.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://callnode.io/signup
- group: start
  title: ''
  type: Login
  url: https://callnode.io/login
- group: operate
  title: ''
  type: Support
  url: https://callnode.io/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.callnode.io/status/callnode
- group: auth
  title: ''
  type: Security
  url: https://callnode.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callnode.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callnode.io/privacy
- group: build
  title: ''
  type: Integrations
  url: https://callnode.io/integrations
- group: agent
  title: ''
  type: MCPIntegration
  url: https://callnode.io/integrations/mcp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cnchg
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cnchg/CallNode
- group: other
  title: ''
  type: X
  url: https://x.com/callnodeio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@callnode
- group: commercial
  href: https://artifacts.apis.io/callnode-io/terms/callnode-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callnode-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callnode-io/privacy/callnode-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callnode-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callnode-io/eligibility/callnode-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callnode-io-eligibility.yml
created: '2026-11-03'
description: 'CallNode (callnode.io, operated by Mobiiworx Inc.) provides phone numbers as infrastructure for voice AI: it connects phone calls and texts to AI agents and automation workflows such as CrewAI, LiveKit, n8n, Flowise or any native webhook. Developers provision a number, point it at a webhook or WebSocket, and handle real voice, SMS and MMS traffic across US and Canada coverage with pay-as-you-go pricing, plus SIP trunking, email, fax, test mode, an MCP integration for Claude and ChatGPT, and a wholesale offering for service providers.'
finops:
- has_sources: true
  method: derived
  name: CallNode Finops
  primary_unit: ''
  service_category: ''
  slug: callnode-io-finops
  template: true
image: https://callnode.io/opengraph-image?b8103931760f3731
json_schemas:
- name: EmailMessage
  property_count: 26
  slug: callnode-io-email-message
- name: OriginateRequest
  property_count: 10
  slug: callnode-io-originate-request
- name: PhoneNumber
  property_count: 14
  slug: callnode-io-phone-number
- name: SendEmailRequest
  property_count: 13
  slug: callnode-io-send-email-request
- name: SipTrunk
  property_count: 18
  slug: callnode-io-sip-trunk
- name: VoiceConfig
  property_count: 7
  slug: callnode-io-voice-config
jsonld:
- class_count: 27
  name: Callnode Io Context
  property_count: 125
  slug: callnode-io-context
layout: provider
mcp_servers:
- description: CallNode hosts a remote Model Context Protocol server at https://mcp.callnode.io/mcp (Streamable HTTP) that lets an AI assistant read call and message history, send texts, place calls with the CallNod
  name: CallNode MCP Server
  slug: callnode-mcp-server
modified: '2026-11-03'
name: CallNode
nav: Providers
network: true
overview: 'CallNode publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Call Records API, Email API, Faxes API, and 5 more. Tagged areas include Company, Voice AI, Telephony, Phone Numbers, and SMS.


  The CallNode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CallNode''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 51 more developer resources.'
plans:
- name: CallNode Plans Pricing
  plan_count: 3
  slug: callnode-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: CallNode Rate Limits
  slug: callnode-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: CallNode API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 8
  slug: callnode-io-rules
score:
  band: exemplar
  composite: 72.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 20.4
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.26
  coverage:
    artifact_dirs: 40
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 75.0
    developer_ergonomics: 64.5
    discoverability: 78.3
    operational_transparency: 83.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/callnode-io/callnode-io-2026-12-08T195225.png
security:
- kind: authentication
  name: CallNode Authentication
  slug: callnode-io-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: CallNode Domain Security
  slug: callnode-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CallNode Vulnerability Disclosure
  slug: callnode-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CallNode Trust Center
  slug: callnode-io-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
skill_count: 7
skills:
- name: place-an-outbound-call
  slug: callnode-io-place-an-outbound-call
  url: https://artifacts.apis.io/callnode-io/skills/callnode-io-place-an-outbound-call.md
- name: provision-a-phone-number
  slug: callnode-io-provision-a-phone-number
  url: https://artifacts.apis.io/callnode-io/skills/callnode-io-provision-a-phone-number.md
- name: review-call-history
  slug: callnode-io-review-call-history
  url: https://artifacts.apis.io/callnode-io/skills/callnode-io-review-call-history.md
- name: send-a-fax
  slug: callnode-io-send-a-fax
  url: https://artifacts.apis.io/callnode-io/skills/callnode-io-send-a-fax.md
- name: send-an-sms-or-mms
  slug: callnode-io-send-an-sms-or-mms
  url: https://artifacts.apis.io/callnode-io/skills/callnode-io-send-an-sms-or-mms.md
- name: send-email-from-a-verified-domain
  slug: callnode-io-send-email-from-a-verified-domain
  url: https://artifacts.apis.io/callnode-io/skills/callnode-io-send-email-from-a-verified-domain.md
- name: set-up-a-sip-trunk
  slug: callnode-io-set-up-a-sip-trunk
  url: https://artifacts.apis.io/callnode-io/skills/callnode-io-set-up-a-sip-trunk.md
slug: callnode-io
tags:
- Company
- Voice AI
- Telephony
- Phone Numbers
- SMS
- Webhook
- SIP Trunking
- AI Agents
- Communications
website: https://callnode.io/
---
