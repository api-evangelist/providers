---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Klipy Agentic Access
  operation_count: 14
  slug: klipy-ai-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.klipy.ai/api/v1
  baseurl_source: declared
  description: Endpoints for validating API key authentication.
  name: Klipy Authentication API
  slug: klipy-ai-authentication-api
- baseURL: https://api.klipy.ai/api/v1
  baseurl_source: declared
  description: Endpoints for reading and mutating company records.
  name: Klipy Companies API
  slug: klipy-ai-companies-api
- baseURL: https://api.klipy.ai/api/v1
  baseurl_source: declared
  description: Endpoints for reading and creating interaction and activity records.
  name: Klipy Interactions API
  slug: klipy-ai-interactions-api
- baseURL: https://api.klipy.ai/api/v1
  baseurl_source: declared
  description: Endpoints for reading and mutating person records.
  name: Klipy People API
  slug: klipy-ai-people-api
artifact_total: 20
asyncapis:
- description: ''
  name: Klipy Ai Webhooks
  slug: klipy-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/klipy-ai/capabilities/klipy-ai-capability-edges.yml
  title: Klipy Business Capability Map
  type: CapabilityMap
  url: capabilities/klipy-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/klipy-ai/agentic-access/klipy-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/klipy-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/klipy-ai/plans/klipy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klipy-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/klipy-ai/rules/klipy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/klipy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/klipy-ai/json-ld/klipy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/klipy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/klipy-ai/vocabulary/klipy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/klipy-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/klipy-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/klipy-ai/asyncapi/klipy-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/klipy-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/klipy-ai/data-model/klipy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klipy-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/klipy-ai/changelog/klipy-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/klipy-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://klipy.ai/security
- group: design
  href: https://artifacts.apis.io/klipy-ai/errors/klipy-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/klipy-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/klipy-ai/conformance/klipy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klipy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klipy-ai/llms/klipy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klipy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/klipy-ai/well-known/klipy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klipy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/klipy-ai/hosts/klipy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klipy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/klipy-ai/vendors/klipy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klipy-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://klipy.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://app.klipy.ai/sign-up?ref=start_free_navbar_home&journey_stage=problem-aware&source_section=nav&cta_id=start_free
- group: auth
  title: ''
  type: Security
  url: https://klipy.ai/security
- group: company
  title: ''
  type: Newsroom
  url: https://klipy.ai/press
- group: docs
  title: ''
  type: Documentation
  url: https://klipy.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://klipy.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://klipy.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://klipy.ai/docs/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/klipy-ai/authentication/klipy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klipy-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/klipy-ai/security/klipy-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/klipy-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/klipy-ai/security/klipy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klipy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klipy.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://klipy.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://klipy.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klipy.ai/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://klipy.ai/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://app.klipy.ai/roadmap
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.klipy.ai
created: '2026-11-13'
description: Klipy provides an AI-driven Chief Revenue Officer (CRO) and sales agent platform for owner‑led firms. It integrates with email, calendar, and CRM tools to capture, close, and compound deals autonomously while allowing human approval at each step. The service offers a free forever tier, supports multiple integrations (Gmail, Outlook, LinkedIn, WhatsApp, Google Meet, Microsoft Teams, Zoom, ChatGPT), and emphasizes data security with SOC 2, ISO 27001, and HIPAA compliance in progress.
image: https://klipy.ai/og.png
json_schemas:
- name: InteractionCreateRequest
  property_count: 9
  slug: klipy-ai-interaction-create-request
- name: InteractionsQueryRequest
  property_count: 3
  slug: klipy-ai-interactions-query-request
- name: PeopleQueryRequest
  property_count: 3
  slug: klipy-ai-people-query-request
- name: PersonCreateRequest
  property_count: 5
  slug: klipy-ai-person-create-request
- name: PersonUpdateRequest
  property_count: 13
  slug: klipy-ai-person-update-request
- name: PersonUpsertRequest
  property_count: 13
  slug: klipy-ai-person-upsert-request
jsonld:
- class_count: 20
  name: Klipy Ai Context
  property_count: 48
  slug: klipy-ai-context
layout: provider
modified: '2026-11-13'
name: Klipy
nav: Providers
network: true
overview: 'Klipy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Companies API, Interactions API, and 1 more. Tagged areas include Artificial Intelligence, Sales, CRO, Automation, and Software-as-a-Service.


  The Klipy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Klipy''s developer surface includes changelog, support, signup flow, documentation, API reference, getting-started guide, authentication, and 28 more developer resources.'
plans:
- name: Klipy Plans Pricing
  plan_count: 2
  slug: klipy-ai-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Klipy API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: klipy-ai-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.98
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/klipy-ai/klipy-ai-2026-12-08T223024.png
security:
- kind: authentication
  name: Klipy Authentication
  slug: klipy-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Klipy Domain Security
  slug: klipy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Klipy Trust Center
  slug: klipy-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: klipy-ai-company-lifecycle
  slug: klipy-ai-company-lifecycle
  url: https://artifacts.apis.io/klipy-ai/skills/klipy-ai-company-lifecycle.md
- name: klipy-ai-create-and-retrieve-person
  slug: klipy-ai-create-and-retrieve-person
  url: https://artifacts.apis.io/klipy-ai/skills/klipy-ai-create-and-retrieve-person.md
slug: klipy-ai
tags:
- Artificial Intelligence
- Sales
- CRO
- Automation
- Software-as-a-Service
website: https://klipy.ai/
---
