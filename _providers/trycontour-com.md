---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Contour Agentic Access
  operation_count: 16
  slug: trycontour-com-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- description: Remote MCP server hosted on the Contour documentation site (Mintlify) that lets agents search and read the Contour API documentation and OpenAPI specification.
  name: Contour Docs MCP Server
  slug: contour-docs-mcp
- baseURL: https://api.contourvoice.com
  baseurl_source: declared
  description: Place outbound calls and read their state, recordings and transcripts.
  name: Contour Calls API
  slug: trycontour-com-calls-api
- baseURL: https://api.contourvoice.com
  baseurl_source: declared
  description: 'Follow and cancel tasks: one goal and every call an agent makes toward it.'
  name: Contour Tasks API
  slug: trycontour-com-tasks-api
- baseURL: https://api.contourvoice.com
  baseurl_source: declared
  description: Register URLs to receive signed events, send test events, and inspect or retry deliveries.
  name: Contour Webhook Endpoints API
  slug: trycontour-com-webhook-endpoints-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/trycontour-com/agentic-access/trycontour-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trycontour-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trycontour-com/rate-limits/trycontour-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trycontour-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/trycontour-com/rules/trycontour-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trycontour-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trycontour-com/json-ld/trycontour-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trycontour-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trycontour-com/vocabulary/trycontour-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trycontour-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trycontour-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trycontour-com/data-model/trycontour-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trycontour-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trycontour-com/conventions/trycontour-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trycontour-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/trycontour-com/conventions/trycontour-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trycontour-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/trycontour-com/sandbox/trycontour-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trycontour-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trycontour.com
- group: auth
  href: https://artifacts.apis.io/trycontour-com/authentication/trycontour-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trycontour-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trycontour.com
- group: design
  href: https://artifacts.apis.io/trycontour-com/lifecycle/trycontour-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trycontour-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trycontour-com/errors/trycontour-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/trycontour-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/trycontour-com/errors/trycontour-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trycontour-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trycontour-com/conformance/trycontour-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trycontour-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trycontour-com/llms/trycontour-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trycontour-com-llms.txt
- group: other
  href: https://artifacts.apis.io/trycontour-com/a2a/trycontour-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trycontour-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/trycontour-com/mcp/trycontour-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trycontour-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trycontour-com/well-known/trycontour-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trycontour-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trycontour-com/hosts/trycontour-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trycontour-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/trycontour-com/integrations/trycontour-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trycontour-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trycontour-com/vendors/trycontour-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trycontour-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trycontour-com/security/trycontour-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trycontour-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trycontour-com/security/trycontour-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trycontour-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trycontour.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trycontour.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trycontour.com/api-reference/calls/create-call
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trycontour.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://trycontour.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trycontour.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trycontour.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://trycontour.com/security
- group: start
  title: ''
  type: Login
  url: https://app.trycontour.com
- group: operate
  title: ''
  type: Support
  url: https://trycontour.com/faq
- group: build
  title: ''
  type: Integrations
  url: https://trycontour.com/integrations
created: '2026-12-24'
description: Contour (Contour Software Inc., also known as Contour AI) is a New York-based, Y Combinator-backed voice AI platform for healthcare operations. Its AI voice agents make and answer routine operational phone calls for imaging groups, hospitals, clinics, labs and pharmacies (scheduling, results and critical findings, prior authorization, referrals, patient outreach) and write outcomes to RIS, PACS, EHR and LIS systems. The Contour API lets a backend place outbound calls, follow multi-attempt tasks, read call results, transcripts and recordings, and receive HMAC-signed webhooks.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: CallObject
  property_count: 17
  slug: trycontour-com-call-object
- name: CreateCallRequest
  property_count: 5
  slug: trycontour-com-create-call-request
- name: TaskObject
  property_count: 14
  slug: trycontour-com-task-object
- name: WebhookDeliveryDetail
  property_count: 15
  slug: trycontour-com-webhook-delivery-detail
- name: WebhookDeliverySummary
  property_count: 13
  slug: trycontour-com-webhook-delivery-summary
- name: WebhookEndpointSecretResponse
  property_count: 10
  slug: trycontour-com-webhook-endpoint-secret-response
jsonld:
- class_count: 24
  name: Trycontour Com Context
  property_count: 66
  slug: trycontour-com-context
layout: provider
mcp_servers:
- description: Remote MCP server hosted by Mintlify on the Contour documentation site. It exposes documentation search and read tools over the Contour docs and OpenAPI; it does NOT place calls or call the Contour RE
  name: Contour Docs MCP Server
  slug: contour-docs-mcp-server
modified: '2026-12-24'
name: Contour
nav: Providers
network: true
overview: 'Contour publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Calls API, Tasks API, Webhook Endpoints API, and 1 more. Tagged areas include Company, Voice AI, Healthcare, Telephony, and AI Agents.


  The Contour catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Contour''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 30 more developer resources.'
plans:
- name: Contour Plans Pricing
  plan_count: 0
  slug: trycontour-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Contour Rate Limits
  slug: trycontour-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Contour API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 3
  slug: trycontour-com-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 12.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.32
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 80.5
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Contour Authentication
  slug: trycontour-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Contour Domain Security
  slug: trycontour-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Contour Trust Center
  slug: trycontour-com-trust-center
  summary_line: SOC 2 Type 2, HIPAA
skill_count: 3
skills:
- name: contour
  slug: trycontour-com-contour-skill
  url: https://artifacts.apis.io/trycontour-com/skills/trycontour-com-contour-skill.md
- name: manage-webhooks
  slug: trycontour-com-manage-webhooks
  url: https://artifacts.apis.io/trycontour-com/skills/trycontour-com-manage-webhooks.md
- name: place-call-and-track-outcome
  slug: trycontour-com-place-call-and-track-outcome
  url: https://artifacts.apis.io/trycontour-com/skills/trycontour-com-place-call-and-track-outcome.md
slug: trycontour-com
tags:
- Company
- Voice AI
- Healthcare
- Telephony
- AI Agents
- Webhook
- Healthcare Operations
website: https://trycontour.com
---
