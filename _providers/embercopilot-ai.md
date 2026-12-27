---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Ember AI Agentic Access
  operation_count: 7
  slug: embercopilot-ai-agentic-access
  summary_line: 7 operations · 6 acting
api_count: 3
apis:
- baseURL: https://api.embercopilot.ai/v1
  baseurl_source: declared
  description: API for patient eligibility checks - general eligibility against a specified payer, Medicare discovery, and listing supported payers - so healthcare providers can confirm coverage and retrieve eligibi
  name: Ember Eligibility API
  slug: eligibility-api
- baseURL: https://api.embercopilot.ai/v1
  baseurl_source: declared
  description: Generate complete charge lists with CPT/HCPCS codes, ICD-10-CM diagnoses, and modifiers
  name: Ember AI Charge Capture API
  slug: embercopilot-ai-charge-capture-api
- baseURL: https://api.embercopilot.ai/v1
  baseurl_source: declared
  description: Review submitted charges against clinical documentation for compliance
  name: Ember AI Coding Audit API
  slug: embercopilot-ai-coding-audit-api
- baseURL: https://api.embercopilot.ai/v1
  baseurl_source: declared
  description: Determine E/M CPT codes with detailed Medical Decision Making analysis
  name: Ember AI E/M Coding API
  slug: embercopilot-ai-e-m-coding-api
- baseURL: https://api.embercopilot.ai/v1
  baseurl_source: declared
  description: The Edi API from Ember AI, for edi.
  name: Ember AI Edi API
  slug: embercopilot-ai-edi-api
- baseURL: https://api.embercopilot.ai/v1
  baseurl_source: declared
  description: The Medicare Discovery API from Ember AI, for medicare discovery.
  name: Ember AI Medicare Discovery API
  slug: embercopilot-ai-medicare-discovery-api
- baseURL: https://api.embercopilot.ai/v1
  baseurl_source: declared
  description: The Payers API from Ember AI, for payers.
  name: Ember AI Payers API
  slug: embercopilot-ai-payers-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/embercopilot-ai/agentic-access/embercopilot-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/embercopilot-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/embercopilot-ai/rate-limits/embercopilot-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/embercopilot-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/embercopilot-ai/plans/embercopilot-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/embercopilot-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/rules/embercopilot-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/embercopilot-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/json-ld/embercopilot-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/embercopilot-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/vocabulary/embercopilot-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/embercopilot-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/embercopilot-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/data-model/embercopilot-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/embercopilot-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/conventions/embercopilot-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/embercopilot-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/conventions/embercopilot-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/embercopilot-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.embercopilot.ai/security
- group: operate
  href: https://artifacts.apis.io/embercopilot-ai/lifecycle/embercopilot-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/embercopilot-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/lifecycle/embercopilot-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/embercopilot-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/errors/embercopilot-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/embercopilot-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/errors/embercopilot-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/embercopilot-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/embercopilot-ai/conformance/embercopilot-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/embercopilot-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/embercopilot-ai/overlays/embercopilot-ai-edi-file-ingestion-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/embercopilot-ai-edi-file-ingestion-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/embercopilot-ai/llms/embercopilot-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/embercopilot-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/embercopilot-ai/well-known/embercopilot-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/embercopilot-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/embercopilot-ai/well-known/embercopilot-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/embercopilot-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/embercopilot-ai/hosts/embercopilot-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embercopilot-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/embercopilot-ai/integrations/embercopilot-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/embercopilot-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/embercopilot-ai/vendors/embercopilot-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/embercopilot-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/embercopilot-ai/authentication/embercopilot-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/embercopilot-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/embercopilot-ai/security/embercopilot-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/embercopilot-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/embercopilot-ai/security/embercopilot-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embercopilot-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.embercopilot.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.embercopilot.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.embercopilot.ai/reference
- group: operate
  title: ''
  type: Support
  url: https://help.embercopilot.ai/en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.embercopilot.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.embercopilot.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.embercopilot.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.embercopilot.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.embercopilot.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.embercopilot.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.embercopilot.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/embercopilot
- group: other
  title: ''
  type: X
  url: https://x.com/embercopilotAI
created: '2026-12-15'
description: Ember AI (embercopilot.ai) is an AI revenue integrity platform for specialty physician practices and health systems, auditing every chart to reduce risk and increase net revenue. It automates medical coding and audits, denial prevention and appeals, prior authorization, benefits verification and payment posting, and publishes developer APIs at docs.embercopilot.ai for eligibility checks, medical coding evaluation and EDI file ingestion. Backed by Y Combinator.
image: https://www.embercopilot.ai/brand/ember-ai-social.png
json_schemas:
- name: AuditRequest
  property_count: 5
  slug: embercopilot-ai-audit-request
- name: AuditResponse
  property_count: 4
  slug: embercopilot-ai-audit-response
- name: ChargesRequest
  property_count: 3
  slug: embercopilot-ai-charges-request
- name: ChargesResponse
  property_count: 3
  slug: embercopilot-ai-charges-response
- name: EdiSubmissionRequest
  property_count: 1
  slug: embercopilot-ai-edi-submission-request
- name: EdiSubmissionResponse
  property_count: 5
  slug: embercopilot-ai-edi-submission-response
- name: EligibilityRequest
  property_count: 6
  slug: embercopilot-ai-eligibility-request
- name: EligibilityResponse
  property_count: 5
  slug: embercopilot-ai-eligibility-response
- name: EMRequest
  property_count: 6
  slug: embercopilot-ai-emrequest
- name: EMResponse
  property_count: 5
  slug: embercopilot-ai-emresponse
- name: MedicareDiscoveryRequest
  property_count: 3
  slug: embercopilot-ai-medicare-discovery-request
- name: MedicareDiscoveryResponse
  property_count: 5
  slug: embercopilot-ai-medicare-discovery-response
- name: PayersResponse
  property_count: 2
  slug: embercopilot-ai-payers-response
jsonld:
- class_count: 23
  name: Embercopilot Ai Context
  property_count: 51
  slug: embercopilot-ai-context
layout: provider
modified: '2026-12-15'
name: Ember AI
nav: Providers
network: true
overview: 'Ember AI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ember Eligibility API, Charge Capture API, Coding Audit API, and 4 more. Tagged areas include Company, Healthcare, Revenue Cycle Management, Medical Coding, and Artificial Intelligence.


  The Ember AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ember AI''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Ember AI Plans Pricing
  plan_count: 3
  slug: embercopilot-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Ember AI Rate Limits
  slug: embercopilot-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Ember AI API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 1
  slug: embercopilot-ai-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.3
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.9
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 79.8
    developer_ergonomics: 36.6
    discoverability: 89.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ember AI Authentication
  slug: embercopilot-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ember AI Domain Security
  slug: embercopilot-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ember AI Trust Center
  slug: embercopilot-ai-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: code-and-audit-an-encounter
  slug: embercopilot-ai-code-and-audit-an-encounter
  url: https://artifacts.apis.io/embercopilot-ai/skills/embercopilot-ai-code-and-audit-an-encounter.md
- name: submit-edi-batch
  slug: embercopilot-ai-submit-edi-batch
  url: https://artifacts.apis.io/embercopilot-ai/skills/embercopilot-ai-submit-edi-batch.md
- name: verify-patient-eligibility
  slug: embercopilot-ai-verify-patient-eligibility
  url: https://artifacts.apis.io/embercopilot-ai/skills/embercopilot-ai-verify-patient-eligibility.md
slug: embercopilot-ai
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Medical Coding
- Artificial Intelligence
- Insurance Eligibility
- EDI
- Prior Authorization
website: https://www.embercopilot.ai
---
