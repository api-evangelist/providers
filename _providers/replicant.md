---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Replicant Agentic Access
  operation_count: 2
  slug: replicant-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.replicant.ai/api/v2
  baseurl_source: declared
  description: The Replicant API from Replicant — 2 operation(s) for replicant.
  name: Replicant API
  phrasing_intents:
  - id: placeCall
    intent: Place an outbound call
    question: How do I call a number through a campaign?
  - id: sendSMS
    intent: Send an outbound SMS
    question: How do I send an SMS to a number from a campaign?
  phrasing_ops: 2
  slug: replicant-replicant-api
artifact_total: 13
asyncapis:
- description: ''
  name: Replicant Outbound Call Status Webhooks
  slug: replicant-outbound-call-status-webhooks
common:
- group: other
  href: https://artifacts.apis.io/replicant/capabilities/replicant-capability-edges.yml
  title: Replicant Business Capability Map
  type: CapabilityMap
  url: capabilities/replicant-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/replicant/agentic-access/replicant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/replicant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/replicant/authentication/replicant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/replicant-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.replicant.com/
- group: company
  title: ''
  type: Blog
  url: https://www.replicant.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.replicant.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.replicant.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.replicant.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replicant-ai
- group: agent
  href: https://artifacts.apis.io/replicant/llms/replicant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replicant-llms.txt
- group: design
  href: https://artifacts.apis.io/replicant/lifecycle/replicant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/replicant-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/replicant/security/replicant-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/replicant-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/replicant/security/replicant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/replicant-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/replicant/security/replicant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/replicant-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.replicant.com/safety-ai-security
- group: design
  href: https://artifacts.apis.io/replicant/conformance/replicant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/replicant-conformance.yml
- group: auth
  href: https://artifacts.apis.io/replicant/security/replicant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replicant-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/replicant/openapi/_original/replicant-outbound-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/replicant-outbound-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/replicant/overlays/replicant-outbound-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/replicant-outbound-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/replicant/conventions/replicant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/replicant-conventions.yml
- group: design
  href: https://artifacts.apis.io/replicant/errors/replicant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/replicant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/replicant/data-model/replicant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/replicant-data-model.yml
- group: design
  href: https://artifacts.apis.io/replicant/asyncapi/replicant-outbound-call-status-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/replicant-outbound-call-status-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/replicant/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/replicant/plans/replicant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replicant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/replicant/rate-limits/replicant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/replicant-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.replicant.com/contact-center-automation/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.replicant.com/contact
- group: commercial
  href: https://artifacts.apis.io/replicant/terms/replicant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/replicant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/replicant/privacy/replicant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/replicant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/replicant/compliance/replicant-compliance.yml
  title: ''
  type: Attestations
  url: compliance/replicant-compliance.yml
- group: docs
  href: https://artifacts.apis.io/replicant/ai-preferences/replicant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/replicant-ai-preferences.yml
created: '2026-07-17'
description: Replicant is an enterprise agentic customer service platform that automates high-volume contact center conversations across voice, chat, and messaging, and analyzes 100% of interactions for QA, compliance, and automation insights. Its two products — Conversation Automation and Conversation Intelligence — replicate top-performing human agents using a hybrid agentic-plus-deterministic architecture with human-in-the-loop escalation, and integrate with existing CCaaS, CRM, telephony, and ticketing stacks. Replicant is telephony-native, runs multi-region on Google Cloud, and is built for SOC 2, HIPAA, PCI, and GDPR requirements. It is sales-led with no public developer portal, but it does publish one machine-readable contract — the Replicant Outbound API (OpenAPI 3.0.0, v2.0.1), served from the provider's own Swagger UI at docs.replicant.ai and live on api.replicant.ai — which places outbound AI voice calls and SMS against a configured campaign and notifies the caller of call status.
finops:
- has_sources: true
  method: derived
  name: Replicant Finops
  primary_unit: ''
  service_category: ''
  slug: replicant-finops
  template: true
image: https://cdn.prod.website-files.com/67977c1e48dbb17d41f9520b/67a0beb2e1e43c91319354bb_Featured-Image.png
layout: provider
modified: '2026-09-16'
name: Replicant
nav: Providers
network: true
overview: 'Replicant publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contact Center, Conversational AI, Customer Service, and Voice AI.


  The Replicant catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Replicant''s developer surface includes authentication, engineering blog, pricing, support, and 28 more developer resources.'
plans:
- name: Replicant Plans Pricing
  plan_count: 3
  slug: replicant-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Replicant Rate Limits
  slug: replicant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Replicant API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: replicant-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 17.9
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.4
  coverage:
    artifact_dirs: 35
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 65.8
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/replicant/replicant-2026-08-17T081526.png
security:
- kind: authentication
  name: Replicant Authentication
  slug: replicant-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Replicant Domain Security
  slug: replicant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Replicant Vulnerability Disclosure
  slug: replicant-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Replicant Trust Center
  slug: replicant-trust-center
  summary_line: SOC 2 Type 2, PCI DSS, HIPAA, GDPR
skill_count: 2
skills:
- name: Place an outbound Replicant call
  slug: replicant-place-outbound-call
  url: https://artifacts.apis.io/replicant/skills/replicant-place-outbound-call.md
- name: Send an outbound Replicant SMS
  slug: replicant-send-outbound-sms
  url: https://artifacts.apis.io/replicant/skills/replicant-send-outbound-sms.md
slug: replicant
tags:
- Company
- Contact Center
- Conversational AI
- Customer Service
- Voice AI
- Contact Center Automation
- AI Agents
- Conversation Intelligence
website: https://www.replicant.com/
---
