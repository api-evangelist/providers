---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
  score: 42.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.vortexiq.ai
  baseurl_source: declared
  description: Vortex IQ API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Vortex IQ API
  slug: vortexiq-ai-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/vortexiq-ai/capabilities/vortexiq-ai-capability-edges.yml
  title: Vortex IQ Business Capability Map
  type: CapabilityMap
  url: capabilities/vortexiq-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vortexiq-ai/plans/vortexiq-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vortexiq-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vortexiq-ai/rules/vortexiq-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vortexiq-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vortexiq-ai/json-ld/vortexiq-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vortexiq-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vortexiq-ai/vocabulary/vortexiq-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vortexiq-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vortexiq-ai/data-model/vortexiq-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vortexiq-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.vortexiq.ai/trust/trust-center
- group: auth
  title: ''
  type: Security
  url: https://www.vortexiq.ai/trust/trust-center
- group: design
  href: https://artifacts.apis.io/vortexiq-ai/conformance/vortexiq-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vortexiq-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vortexiq-ai/llms/vortexiq-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vortexiq-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/vortexiq-ai/a2a/vortexiq-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vortexiq-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/vortexiq-ai/well-known/vortexiq-ai-vortexiq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vortexiq-ai-vortexiq-security.txt
- group: auth
  href: https://artifacts.apis.io/vortexiq-ai/well-known/vortexiq-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vortexiq-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/vortexiq-ai/well-known/vortexiq-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vortexiq-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vortexiq-ai/hosts/vortexiq-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vortexiq-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vortexiq-ai/vendors/vortexiq-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vortexiq-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vortexiq.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vortexiq.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vortexiq.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.vortexiq.ai/press
- group: start
  title: ''
  type: Login
  url: https://app.vortexiq.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.vortexiq.ai/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.vortexiq.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.vortexiq.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.vortexiq.ai/resources/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vortexiq.ai/
- group: auth
  href: https://artifacts.apis.io/vortexiq-ai/security/vortexiq-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vortexiq-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vortexiq-ai/security/vortexiq-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vortexiq-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vortexiq-ai/security/vortexiq-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vortexiq-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vortexiq.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://vortexiq.ai/openapi.json
  - status: null
    url: https://docs.vortexiq.ai/mcp
  - status: 401
    url: https://app.vortexiq.ai/mcp
  - status: 200
    url: https://vortexiq.ai/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Vortex IQ builds an AI workforce for e‑commerce merchants, agencies and developers. Their platform detects revenue‑leaking issues, explains causes, and proposes safe, approved actions. With AI‑driven agents, merchants get automated diagnostics, fixes, and growth‑focused recommendations while retaining human control over changes. The service includes AI crews for store health, development, SEO, ads, and more, backed by Google Gemini and ISO‑27001 compliance.
image: https://www.vortexiq.ai/og/default.png
json_schemas:
- name: PostLoginRequest
  property_count: 3
  slug: vortexiq-ai-post-login-request
- name: PostLoginResponse
  property_count: 4
  slug: vortexiq-ai-post-login-response
jsonld:
- class_count: 2
  name: Vortexiq Ai Context
  property_count: 7
  slug: vortexiq-ai-context
layout: provider
modified: '2026-11-28'
name: Vortex IQ
nav: Providers
network: true
overview: 'Vortex IQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, E-Commerce, Automation, and Software-as-a-Service.


  The Vortex IQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vortex IQ''s developer surface includes pricing, getting-started guide, changelog, engineering blog, API reference, and 25 more developer resources.'
plans:
- name: Vortex IQ Plans Pricing
  plan_count: 7
  slug: vortexiq-ai-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Vortex IQ API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: vortexiq-ai-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 40.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 30.2
    discoverability: 85.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vortex IQ Domain Security
  slug: vortexiq-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vortex IQ Vulnerability Disclosure
  slug: vortexiq-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Vortex IQ Trust Center
  slug: vortexiq-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: vortexiq-ai
tags:
- Company
- Artificial Intelligence
- E-Commerce
- Automation
- Software-as-a-Service
- Platform
website: https://vortexiq.ai/
---
