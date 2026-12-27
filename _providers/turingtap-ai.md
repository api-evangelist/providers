---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: TuringTap Agentic Access
  operation_count: 19
  slug: turingtap-ai-agentic-access
  summary_line: 19 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Billing API from TuringTap — 2 operation(s) for billing.
  name: TuringTap Billing API
  slug: turingtap-ai-billing-api
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Handoffs API from TuringTap — 3 operation(s) for handoffs.
  name: TuringTap Handoffs API
  slug: turingtap-ai-handoffs-api
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Health API from TuringTap — 1 operation(s) for health.
  name: TuringTap Health API
  slug: turingtap-ai-health-api
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Keys API from TuringTap — 2 operation(s) for keys.
  name: TuringTap Keys API
  slug: turingtap-ai-keys-api
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Me API from TuringTap — 1 operation(s) for me.
  name: TuringTap Me API
  slug: turingtap-ai-me-api
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Push API from TuringTap — 1 operation(s) for push.
  name: TuringTap Push API
  slug: turingtap-ai-push-api
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Sessions API from TuringTap — 2 operation(s) for sessions.
  name: TuringTap Sessions API
  slug: turingtap-ai-sessions-api
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Settings API from TuringTap — 1 operation(s) for settings.
  name: TuringTap Settings API
  slug: turingtap-ai-settings-api
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Stripe API from TuringTap — 1 operation(s) for stripe.
  name: TuringTap Stripe API
  slug: turingtap-ai-stripe-api
- baseURL: https://api.turingtap.ai
  baseurl_source: declared
  description: The Tos API from TuringTap — 2 operation(s) for tos.
  name: TuringTap Tos API
  slug: turingtap-ai-tos-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/turingtap-ai/capabilities/turingtap-ai-capability-edges.yml
  title: TuringTap Business Capability Map
  type: CapabilityMap
  url: capabilities/turingtap-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/turingtap-ai/agentic-access/turingtap-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turingtap-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/turingtap-ai/rules/turingtap-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/turingtap-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/turingtap-ai/json-ld/turingtap-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/turingtap-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/turingtap-ai/vocabulary/turingtap-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/turingtap-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/turingtap-ai/data-model/turingtap-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/turingtap-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/turingtap-ai/errors/turingtap-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/turingtap-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/turingtap-ai/conformance/turingtap-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turingtap-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/turingtap-ai/llms/turingtap-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turingtap-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/turingtap-ai/hosts/turingtap-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turingtap-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/turingtap-ai/vendors/turingtap-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turingtap-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turingtap.ai/legal/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://turingtap.ai/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turingtap.ai/legal/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://turingtap.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/turingtap-ai/authentication/turingtap-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turingtap-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/turingtap-ai/security/turingtap-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turingtap-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turingtap.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://turingtap.ai/docs
- group: other
  title: ''
  type: Download
  url: https://turingtap.ai/download
- group: commercial
  title: ''
  type: Pricing
  url: https://turingtap.ai/billing
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/turingtap
created: '2026-11-27'
description: TuringTap provides a MITM proxy service that lets AI agents observe and interact with live HTTP(S) traffic. It offers real‑time visibility into API requests and responses, with human‑in‑the‑loop handoff for authentication challenges such as 2FA or captchas. The platform includes a desktop agent, API key access, and open‑source components, enabling developers to integrate AI‑driven testing without building their own traffic interception infrastructure.
image: https://turingtap.ai/og.png
json_schemas:
- name: HandoffOut
  property_count: 7
  slug: turingtap-ai-handoff-out
- name: KeyCreateOut
  property_count: 5
  slug: turingtap-ai-key-create-out
- name: MeOut
  property_count: 6
  slug: turingtap-ai-me-out
- name: SessionListOut
  property_count: 4
  slug: turingtap-ai-session-list-out
- name: SessionOut
  property_count: 4
  slug: turingtap-ai-session-out
- name: TosStatusOut
  property_count: 5
  slug: turingtap-ai-tos-status-out
jsonld:
- class_count: 18
  name: Turingtap Ai Context
  property_count: 40
  slug: turingtap-ai-context
layout: provider
modified: '2026-11-27'
name: TuringTap
nav: Providers
network: true
overview: 'TuringTap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Billing API, Handoffs API, Health API, and 7 more. Tagged areas include Artificial Intelligence, Proxy, Traffic, Human-in-the-loop, and MITM.


  The TuringTap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TuringTap''s developer surface includes getting-started guide, authentication, documentation, pricing, and 18 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: TuringTap API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 1
  slug: turingtap-ai-rules
score:
  band: developing
  composite: 40.4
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
    base: 40.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 60.5
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
  name: TuringTap Authentication
  slug: turingtap-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TuringTap Domain Security
  slug: turingtap-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: turingtap-ai
tags:
- Artificial Intelligence
- Proxy
- Traffic
- Human-in-the-loop
- MITM
website: https://turingtap.ai/
---
