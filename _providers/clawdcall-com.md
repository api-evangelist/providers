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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ClawdCall Agentic Access
  operation_count: 4
  slug: clawdcall-com-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.clawdcall.com
  baseurl_source: declared
  description: The Cc API from ClawdCall — 3 operation(s) for cc.
  name: ClawdCall Cc API
  slug: clawdcall-com-cc-api
- baseURL: https://api.clawdcall.com
  baseurl_source: declared
  description: The External API from ClawdCall — 1 operation(s) for external.
  name: ClawdCall External API
  slug: clawdcall-com-external-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/clawdcall-com/capabilities/clawdcall-com-capability-edges.yml
  title: ClawdCall Business Capability Map
  type: CapabilityMap
  url: capabilities/clawdcall-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clawdcall-com/agentic-access/clawdcall-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clawdcall-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clawdcall-com/plans/clawdcall-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clawdcall-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clawdcall-com/rules/clawdcall-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clawdcall-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clawdcall-com/json-ld/clawdcall-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clawdcall-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clawdcall-com/vocabulary/clawdcall-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clawdcall-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clawdcall-com/data-model/clawdcall-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clawdcall-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/clawdcall-com/errors/clawdcall-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clawdcall-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clawdcall-com/conformance/clawdcall-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clawdcall-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clawdcall-com/llms/clawdcall-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clawdcall-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/clawdcall-com/well-known/clawdcall-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clawdcall-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clawdcall-com/hosts/clawdcall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clawdcall-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/clawdcall-com/vendors/clawdcall-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clawdcall-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clawdcall.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clawdcall.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://clawdcall.com/pricing/
- group: start
  href: https://app.clawdcall.com/login/
  title: ''
  type: Login
  url: https://app.clawdcall.com/login/?utm_source=clawdcall&utm_medium=homepage&utm_campaign=homepage_cta&utm_content=top_nav_login
- group: company
  title: ''
  type: Blog
  url: https://clawdcall.com/blog
- group: auth
  href: https://artifacts.apis.io/clawdcall-com/authentication/clawdcall-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clawdcall-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clawdcall-com/security/clawdcall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clawdcall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clawdcall.com/
- group: commercial
  href: https://artifacts.apis.io/clawdcall-com/terms/clawdcall-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clawdcall-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clawdcall-com/privacy/clawdcall-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clawdcall-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clawdcall-com/eligibility/clawdcall-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clawdcall-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clawdcall-com/ai-preferences/clawdcall-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clawdcall-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://clawdcall.com/.well-known/agent-skills/index.json
created: '2026-11-03'
description: ClawdCall provides AI‑driven voice call execution for agents, enabling automated outbound phone workflows with real‑time transcription and structured outcomes. Built on Dialgood’s voice infrastructure, it offers a free starter tier and pay‑as‑you‑go pricing, supports multiple chat integrations, and includes consent, rate‑limit, and webhook security controls for production use.
image: https://clawdcall.com/site-preview.svg
json_schemas:
- name: OutboundCallRequest
  property_count: 4
  slug: clawdcall-com-outbound-call-request
- name: SignupOtpRequest
  property_count: 2
  slug: clawdcall-com-signup-otp-request
- name: VerifyOtpRequest
  property_count: 3
  slug: clawdcall-com-verify-otp-request
jsonld:
- class_count: 3
  name: Clawdcall Com Context
  property_count: 7
  slug: clawdcall-com-context
layout: provider
modified: '2026-11-03'
name: ClawdCall
nav: Providers
network: true
overview: 'ClawdCall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Cc API and External API. Tagged areas include Artificial Intelligence, Voice, Automation, Agents, and Telephony.


  The ClawdCall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClawdCall''s developer surface includes pricing, engineering blog, authentication, and 23 more developer resources.'
plans:
- name: ClawdCall Plans Pricing
  plan_count: 2
  slug: clawdcall-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: ClawdCall API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: clawdcall-com-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 20.2
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ClawdCall Authentication
  slug: clawdcall-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ClawdCall Domain Security
  slug: clawdcall-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: clawdcall-com
tags:
- Artificial Intelligence
- Voice
- Automation
- Agents
- Telephony
website: https://clawdcall.com/
---
