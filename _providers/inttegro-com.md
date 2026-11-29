---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'Inttegro API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Inttegro API
  slug: inttegro-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/inttegro-com/plans/inttegro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inttegro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inttegro-com/rules/inttegro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/inttegro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/inttegro-com/json-ld/inttegro-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inttegro-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/inttegro-com/vocabulary/inttegro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inttegro-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inttegro-com/data-model/inttegro-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inttegro-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/inttegro-com/conventions/inttegro-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inttegro-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/inttegro-com/conventions/inttegro-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inttegro-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/inttegro-com/authentication/inttegro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inttegro-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/inttegro-com/conformance/inttegro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inttegro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inttegro-com/llms/inttegro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inttegro-com-llms.txt
- group: other
  href: https://artifacts.apis.io/inttegro-com/hosts/inttegro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inttegro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/inttegro-com/vendors/inttegro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inttegro-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://studio.inttegro.com/api/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inttegro.com/terms
- group: auth
  title: ''
  type: Security
  url: https://inttegro.com/security
- group: build
  title: ''
  type: SDKs
  url: https://studio.inttegro.com/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inttegro.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://inttegro.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://studio.inttegro.com/guides/accept-a-payment
- group: start
  title: ''
  type: DeveloperPortal
  url: https://inttegro.com/developers
- group: company
  title: ''
  type: Blog
  url: https://blog.inttegro.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://studio.inttegro.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://inttegro.com/changelog
- group: auth
  href: https://artifacts.apis.io/inttegro-com/security/inttegro-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inttegro-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inttegro-com/security/inttegro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inttegro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inttegro.com/
coverage:
  checked: '2026-11-12'
  detail: Provider documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 404
    url: https://api.inttegro.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Inttegro provides commerce infrastructure for modern businesses, offering a suite of APIs and SDKs to manage product catalogs, checkout, payments, balances, payouts, refunds, orders, customers, analytics, and AI integrations. The platform enables developers to embed storefronts, create buy links, and automate financial workflows, supporting various payment methods and custom pricing models. It targets online retailers, marketplaces, and businesses seeking to integrate commerce capabilities into their websites or applications.
image: https://inttegro.com/brand/inttegro-social-card.png
json_schemas:
- name: PostAppsCreateRequest
  property_count: 10
  slug: inttegro-com-post-apps-create-request
- name: PostKeysLookupResponse
  property_count: 11
  slug: inttegro-com-post-keys-lookup-response
- name: PostKeysUpdateResponse
  property_count: 11
  slug: inttegro-com-post-keys-update-response
- name: PostOtpInitiateRequest
  property_count: 12
  slug: inttegro-com-post-otp-initiate-request
- name: PostOtpInitiateResponse
  property_count: 14
  slug: inttegro-com-post-otp-initiate-response
- name: PostOtpLookupResponse
  property_count: 14
  slug: inttegro-com-post-otp-lookup-response
jsonld:
- class_count: 53
  name: Inttegro Com Context
  property_count: 134
  slug: inttegro-com-context
layout: provider
modified: '2026-11-12'
name: Inttegro
nav: Providers
network: true
overview: 'Inttegro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Commerce, Payments, Software-as-a-Service, and E-Commerce.


  The Inttegro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inttegro''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: Inttegro Plans Pricing
  plan_count: 2
  slug: inttegro-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Inttegro API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 4
  slug: inttegro-com-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 19.5
      score: 27.7
      weight: 0.15
    base: 37.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.35
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 25.4
    developer_ergonomics: 59.5
    discoverability: 55.4
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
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
    score: 27.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Inttegro Authentication
  slug: inttegro-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Inttegro Domain Security
  slug: inttegro-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Inttegro Vulnerability Disclosure
  slug: inttegro-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: inttegro-com
tags:
- Commerce
- Payments
- Software-as-a-Service
- E-Commerce
website: https://inttegro.com/
---
