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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: paginated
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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.carecycle.ai
  baseurl_source: declared
  description: careCycle API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: careCycle API
  slug: carecycle-api
artifact_total: 12
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carecycle.ai/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.carecycle.ai/docs/api-reference
- group: operate
  href: https://artifacts.apis.io/carecycle/rate-limits/carecycle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carecycle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carecycle/plans/carecycle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carecycle-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/carecycle/rules/carecycle-rules.yml
  title: ''
  type: Spectral
  url: rules/carecycle-rules.yml
- group: design
  href: https://artifacts.apis.io/carecycle/json-ld/carecycle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carecycle-context.jsonld
- group: design
  href: https://artifacts.apis.io/carecycle/vocabulary/carecycle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carecycle-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/carecycle/data-model/carecycle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carecycle-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://carecycle.ai/information-security-policy
- group: auth
  href: https://artifacts.apis.io/carecycle/authentication/carecycle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carecycle-authentication.yml
- group: design
  href: https://artifacts.apis.io/carecycle/lifecycle/carecycle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carecycle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/carecycle/errors/carecycle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carecycle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carecycle/conformance/carecycle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carecycle-conformance.yml
- group: agent
  href: https://artifacts.apis.io/carecycle/llms/carecycle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carecycle-llms.txt
- group: auth
  href: https://artifacts.apis.io/carecycle/well-known/carecycle-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/carecycle-www-security.txt
- group: auth
  href: https://artifacts.apis.io/carecycle/well-known/carecycle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/carecycle-security.txt
- group: agent
  href: https://artifacts.apis.io/carecycle/well-known/carecycle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carecycle-well-known.yml
- group: other
  href: https://artifacts.apis.io/carecycle/hosts/carecycle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carecycle-hosts.yml
- group: other
  href: https://artifacts.apis.io/carecycle/vendors/carecycle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carecycle-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.carecycle.ai/sign-up
- group: operate
  title: ''
  type: ChangeLog
  url: https://carecycle.ai/changelog
- group: auth
  href: https://artifacts.apis.io/carecycle/security/carecycle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/carecycle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/carecycle/security/carecycle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carecycle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.careCycle.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.carecycle.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.carecycle.ai
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.carecycle.ai/roadmap
- group: operate
  title: ''
  type: Support
  url: https://carecycle.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://carecycle.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://carecycle.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carecycle.ai/terms
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/workspace/carecycle
created: '2026-12-13'
description: careCycle provides Medicare voice AI solutions that automate member outreach and support for agencies. Their platform uses conversational AI to call leads, answer member inquiries, and conduct ongoing check‑ins, aiming to increase agent efficiency and extend member longevity. Backed by Y‑Combinator and founded in 2024, careCycle targets the Medicare and ACA agency market with a cloud‑based voice assistant integrated into existing call‑center workflows.
image: https://carecycle.ai/og-home.jpg?v=1
json_schemas:
- name: GetV2InquiriesResponse
  property_count: 5
  slug: carecycle-get-v2-inquiries-response
- name: GetV2SourcesResponse
  property_count: 5
  slug: carecycle-get-v2-sources-response
- name: PostV2CustomersRequest
  property_count: 1
  slug: carecycle-post-v2-customers-request
- name: PostV2CustomersResponse
  property_count: 60
  slug: carecycle-post-v2-customers-response
jsonld:
- class_count: 4
  name: Carecycle Context
  property_count: 66
  slug: carecycle-context
layout: provider
modified: '2026-12-13'
name: careCycle
nav: Providers
network: true
overview: 'careCycle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Medicare, and Voice Assistant.


  The careCycle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  careCycle''s developer surface includes API reference, authentication, signup flow, changelog, documentation, support, engineering blog, and 25 more developer resources.'
plans:
- name: careCycle Plans Pricing
  plan_count: 1
  slug: carecycle-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: careCycle Rate Limits
  slug: carecycle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: careCycle API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: carecycle-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 12.1
      score: 25.0
      weight: 0.15
    base: 44.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.08
  coverage:
    artifact_dirs: 21
    catalog_earned: 75.8
    catalog_earned_first_party: 16.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 47.6
  previous_composite: 46.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: careCycle Authentication
  slug: carecycle-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: careCycle Domain Security
  slug: carecycle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: careCycle Vulnerability Disclosure
  slug: carecycle-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: carecycle
tags:
- Company
- Artificial Intelligence
- Healthcare
- Medicare
- Voice Assistant
website: https://www.careCycle.ai
---
