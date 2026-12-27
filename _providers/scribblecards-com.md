---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Scribble Cards API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Scribble Cards API
  slug: scribblecards-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Scribblecards Com Webhooks
  slug: scribblecards-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/scribblecards-com/rate-limits/scribblecards-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scribblecards-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scribblecards-com/plans/scribblecards-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scribblecards-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scribblecards-com/rules/scribblecards-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scribblecards-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scribblecards-com/json-ld/scribblecards-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scribblecards-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scribblecards-com/vocabulary/scribblecards-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scribblecards-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scribblecards-com/asyncapi/scribblecards-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scribblecards-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/scribblecards-com/data-model/scribblecards-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scribblecards-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/scribblecards-com/conventions/scribblecards-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scribblecards-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scribblecards-com/conventions/scribblecards-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scribblecards-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scribblecards-com/conformance/scribblecards-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scribblecards-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scribblecards-com/llms/scribblecards-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scribblecards-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scribblecards-com/well-known/scribblecards-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scribblecards-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scribblecards-com/hosts/scribblecards-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scribblecards-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scribblecards-com/vendors/scribblecards-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scribblecards-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://scribblecards.com/security
- group: start
  title: ''
  type: Login
  url: https://scribblecards.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://scribblecards.com/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://scribblecards.com/docs/getting-started/what-is-scribble
- group: auth
  href: https://artifacts.apis.io/scribblecards-com/security/scribblecards-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scribblecards-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scribblecards-com/security/scribblecards-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scribblecards-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scribblecards-com/security/scribblecards-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scribblecards-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scribblecards.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scribblecards.com/docs
- group: company
  title: ''
  type: Blog
  url: https://scribblecards.com/blog
- group: company
  title: ''
  type: About
  url: https://scribblecards.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scribblecards.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scribblecards.com/privacy
coverage:
  checked: '2026-11-24'
  detail: Provider docs at https://scribblecards.com are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://scribblecards.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Scribble Cards provides a service for businesses to send personalized handwritten notes and cards via an API. Customers can automate sending birthday, thank‑you, holiday, and other occasion cards, choosing from a variety of designs. The platform handles printing, stamping, and mailing in the United States, offering tools for contact management, campaign scheduling, and integration with CRM systems. Founded by Devon Oak LLC in Austin, TX, Scribble Cards aims to add a personal touch to business communications.
image: https://scribblecards.com/images/social-display-card.png
json_schemas:
- name: DeleteApiV1CardsCardcodeResponse
  property_count: 6
  slug: scribblecards-com-delete-api-v1-cards-cardcode-response
- name: GetApiV1CreditsResponse
  property_count: 6
  slug: scribblecards-com-get-api-v1-credits-response
- name: GetApiV1HandwritingResponse
  property_count: 5
  slug: scribblecards-com-get-api-v1-handwriting-response
- name: GetApiV1MeResponse
  property_count: 10
  slug: scribblecards-com-get-api-v1-me-response
- name: PostApiV1HooksTokenRequest
  property_count: 1
  slug: scribblecards-com-post-api-v1-hooks-token-request
- name: PostApiV1HooksTokenResponse
  property_count: 5
  slug: scribblecards-com-post-api-v1-hooks-token-response
jsonld:
- class_count: 6
  name: Scribblecards Com Context
  property_count: 26
  slug: scribblecards-com-context
layout: provider
modified: '2026-11-23'
name: Scribble Cards
nav: Providers
network: true
overview: 'Scribble Cards is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Handwritten, Cards, and Automation.


  The Scribble Cards catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Scribble Cards'' developer surface includes API reference, getting-started guide, documentation, engineering blog, and 23 more developer resources.'
plans:
- name: Scribble Cards Plans Pricing
  plan_count: 8
  slug: scribblecards-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Scribble Cards Rate Limits
  slug: scribblecards-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Scribble Cards API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: scribblecards-com-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    base: 39.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.12
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scribble Cards Domain Security
  slug: scribblecards-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scribble Cards Vulnerability Disclosure
  slug: scribblecards-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Scribble Cards Trust Center
  slug: scribblecards-com-trust-center
  summary_line: trust center published
slug: scribblecards-com
tags:
- Business
- Handwritten
- Cards
- Automation
website: https://scribblecards.com/
---
