---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Conversica Agentic Access
  operation_count: 1
  slug: conversica-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://integrations-api.conversica.com
  baseurl_source: declared
  description: The Conversica Integrations API API from Conversica — 0 operation(s) for conversica integrations api.
  name: Conversica Integrations API
  slug: conversica-conversica-integrations-api-api
- baseURL: https://integrations-api.conversica.com
  baseurl_source: declared
  description: Posting Lead object data into the Conversica Platform.
  name: Conversica Leads API
  slug: conversica-leads-api
artifact_total: 23
asyncapis:
- description: ''
  name: Conversica Webhooks
  slug: conversica-webhooks
collections:
- collection_type: open
  name: Conversica Integrations API
  slug: open-conversica-integrations-api
common:
- group: other
  href: https://artifacts.apis.io/conversica/overlays/conversica-integrations-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/conversica-integrations-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.conversica.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.conversica.com/hc/en-us/articles/360048601712-Conversica-API-Integration-Manual
- group: docs
  title: ''
  type: APIReference
  url: https://help.conversica.com/hc/en-us/sections/360012154451-Conversica-API
- group: start
  title: ''
  type: GettingStarted
  url: https://help.conversica.com/hc/en-us/articles/360048680052-API-Implementation-Overview
- group: operate
  title: ''
  type: Support
  url: https://help.conversica.com/
- group: company
  title: ''
  type: Blog
  url: https://www.conversica.com/blog
- group: start
  title: ''
  type: Login
  url: https://my.conversica.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conversica.com/legal-info/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conversica.com/legal-info/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.conversica.com/legal-info/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/conversica/security/conversica-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conversica-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conversica/security/conversica-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/conversica-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.conversica.com/
- group: auth
  href: https://artifacts.apis.io/conversica/security/conversica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conversica-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/conversica/authentication/conversica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conversica-authentication.yml
- group: design
  href: https://artifacts.apis.io/conversica/conventions/conversica-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conversica-conventions.yml
- group: design
  href: https://artifacts.apis.io/conversica/conformance/conversica-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conversica-conformance.yml
- group: design
  href: https://artifacts.apis.io/conversica/lifecycle/conversica-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conversica-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.conversica.com/legal-info/conversica-api-terms-of-service
- group: design
  href: https://artifacts.apis.io/conversica/errors/conversica-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conversica-problem-types.yml
- group: design
  href: https://artifacts.apis.io/conversica/asyncapi/conversica-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/conversica-webhooks.yml
- group: design
  href: https://artifacts.apis.io/conversica/vocabulary/conversica-conversation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conversica-conversation-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/conversica/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/conversica/data-model/conversica-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conversica-data-model.yml
- group: start
  href: https://artifacts.apis.io/conversica/sandbox/conversica-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/conversica-sandbox.yml
- group: design
  href: https://artifacts.apis.io/conversica/components/conversica-components.yml
  title: ''
  type: Components
  url: components/conversica-components.yml
- group: build
  href: https://artifacts.apis.io/conversica/packages/conversica-packages.yml
  title: ''
  type: Packages
  url: packages/conversica-packages.yml
- group: operate
  href: https://artifacts.apis.io/conversica/rate-limits/conversica-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conversica-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/conversica/plans/conversica-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conversica-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/conversica/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/conversica/llms/conversica-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conversica-llms.txt
- group: agent
  href: https://artifacts.apis.io/conversica/agentic-access/conversica-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conversica-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/conversica/terms/conversica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conversica-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conversica/privacy/conversica-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conversica-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/conversica/deprecation/conversica-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/conversica-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/conversica/compliance/conversica-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conversica-compliance.yml
- group: other
  href: https://artifacts.apis.io/conversica/eligibility/conversica-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conversica-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/conversica/data-license/conversica-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conversica-data-license.yml
created: '2026-08-01'
description: Conversica is an AI conversation automation company - "The Conversation Company" - whose Revenue Digital Assistants and AI Agents hold two-way, natural-language conversations with leads and customers over email, SMS and website chat to generate demand, answer questions and drive renewals. Founded in 2007 as AutoFerret.com and renamed Conversica in 2014, the San Mateo company serves automotive, sports and entertainment, hospitality, higher education and enterprise teams, and says its platform has powered more than 1.5 billion conversations for 2,000+ teams. Its integration surface is the Conversica Integrations API - a JSON-over-HTTPS, Basic-authenticated endpoint that ingests Lead objects, plus provider-initiated Message, Lead Update and Website Chat lead-creation webhooks delivered to endpoints the customer hosts - alongside packaged connectors for Salesforce, HubSpot, Marketo, Eloqua, Pardot, Microsoft Dynamics and automotive CRMs.
examples:
- key_count: 4
  name: Conversica Chat Lead
  slug: conversica-chat-lead
- key_count: 2
  name: Conversica Chat Webhook Ack
  slug: conversica-chat-webhook-ack
- key_count: 30
  name: Conversica Lead Automotive
  slug: conversica-lead-automotive
- key_count: 10
  name: Conversica Lead Minimal
  slug: conversica-lead-minimal
- key_count: 12
  name: Conversica Lead Update Engagement
  slug: conversica-lead-update-engagement
- key_count: 9
  name: Conversica Lead Update Stage
  slug: conversica-lead-update-stage
- key_count: 7
  name: Conversica Message Received
  slug: conversica-message-received
- key_count: 7
  name: Conversica Message Sent
  slug: conversica-message-sent
finops:
- has_sources: true
  method: derived
  name: Conversica Finops
  primary_unit: ''
  service_category: ''
  slug: conversica-finops
  template: true
image: https://cdn.prod.website-files.com/685300c814434f10e21dadd0/687ab25d596cea9ade1ebbc6_logo.png
layout: provider
modified: '2026-09-16'
name: Conversica
nav: Providers
network: true
overview: 'Conversica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Integrations API and Leads API. Tagged areas include Company, Artificial Intelligence, Conversational AI, AI Agents, and Sales.


  The Conversica catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Conversica''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, code examples, and 32 more developer resources.'
plans:
- name: Conversica Plans Pricing
  plan_count: 0
  slug: conversica-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Conversica Rate Limits
  slug: conversica-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Conversica API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: conversica-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.36
      facet: regulatory
      mean: 18.4
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.65
  coverage:
    artifact_dirs: 41
    catalog_earned: 46.5
    catalog_earned_first_party: 5.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 33.3
    contract_quality: 25.8
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/conversica/conversica-2026-08-07T163802.png
security:
- kind: authentication
  name: Conversica Authentication
  slug: conversica-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Conversica Domain Security
  slug: conversica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Conversica Vulnerability Disclosure
  slug: conversica-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Conversica Trust Center
  slug: conversica-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
skill_count: 2
skills:
- name: Post a lead to a Conversica Assistant
  slug: conversica-post-lead
  url: https://artifacts.apis.io/conversica/skills/conversica-post-lead.md
- name: Receive Conversica message and lead-update webhooks
  slug: conversica-receive-conversation-events
  url: https://artifacts.apis.io/conversica/skills/conversica-receive-conversation-events.md
slug: conversica
tags:
- Company
- Artificial Intelligence
- Conversational AI
- AI Agents
- Sales
- Marketing
- Lead Management
- CRM
- Marketing Automation
- Customer Engagement
- Messaging
- SMS
- Email
- Chat
- Automotive
- Higher Education
- Webhook
website: https://www.conversica.com
---
