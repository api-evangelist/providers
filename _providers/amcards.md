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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Full API documentation for AMcards, describing endpoints for sending cards, managing campaigns, and accessing account resources.
  name: AMcards API
  slug: amcards-api-2
- description: 'AMcards API as documented publicly: 55 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: AMcards API
  slug: amcards-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/amcards/rules/amcards-rules.yml
  title: ''
  type: Spectral
  url: rules/amcards-rules.yml
- group: design
  href: https://artifacts.apis.io/amcards/json-ld/amcards-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amcards-context.jsonld
- group: design
  href: https://artifacts.apis.io/amcards/vocabulary/amcards-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amcards-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amcards/data-model/amcards-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amcards-data-model.yml
- group: auth
  href: https://artifacts.apis.io/amcards/security/amcards-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/amcards-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amcards/authentication/amcards-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amcards-authentication.yml
- group: design
  href: https://artifacts.apis.io/amcards/conformance/amcards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amcards-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amcards/well-known/amcards-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amcards-security.txt
- group: agent
  href: https://artifacts.apis.io/amcards/well-known/amcards-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amcards-well-known.yml
- group: other
  href: https://artifacts.apis.io/amcards/hosts/amcards-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amcards-hosts.yml
- group: other
  href: https://artifacts.apis.io/amcards/vendors/amcards-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amcards-vendors.yml
- group: build
  href: https://artifacts.apis.io/amcards/packages/amcards-packages.yml
  title: ''
  type: SDKs
  url: packages/amcards-packages.yml
- group: build
  href: https://artifacts.apis.io/amcards/packages/amcards-packages.yml
  title: ''
  type: Packages
  url: packages/amcards-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.amcards.com/
- group: start
  title: ''
  type: Login
  url: https://amcards.com/login/
- group: auth
  href: https://artifacts.apis.io/amcards/security/amcards-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amcards-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amcards/security/amcards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amcards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amcards.com/
- group: docs
  title: ''
  type: Documentation
  url: https://amcards.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://amcards.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://amcards.com/signup/free/
- group: operate
  title: ''
  type: Support
  url: https://amcards.com/help/
- group: company
  title: ''
  type: Blog
  url: https://amcards.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://amcards.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amcards.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amcards.com/legal/
coverage:
  checked: '2026-11-16'
  detail: The documentation at https://amcards.com/docs/ provides HTML pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://amcards.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: AMcards provides an Appreciation Marketing platform that enables businesses to send personalized thank‑you cards, gifts, and campaigns to customers. The service automates printing, stamping, and mailing of custom cards, helping companies retain customers, earn referrals, and strengthen relationships. AMcards offers integrations, a pricing page, demo requests, and a free sign‑up, positioning appreciation marketing as a growth strategy for businesses.
image: https://amcards.com/static/icons/amc_logo_flat.png
json_schemas:
- name: PatchApiV1UserUseridRequest
  property_count: 8
  slug: amcards-patch-api-v1-user-userid-request
- name: PostApiV1ContactRequest
  property_count: 16
  slug: amcards-post-api-v1-contact-request
- name: PostApiV1GroupRequest2
  property_count: 2
  slug: amcards-post-api-v1-group-request2
- name: PostApiV1PaymentmethodRequest
  property_count: 5
  slug: amcards-post-api-v1-paymentmethod-request
- name: PostApiV1PaymentmethodRequest2
  property_count: 5
  slug: amcards-post-api-v1-paymentmethod-request2
- name: PostUserDowngradeToFreeWebhookRequest
  property_count: 1
  slug: amcards-post-user-downgrade-to-free-webhook-request
jsonld:
- class_count: 13
  name: Amcards Context
  property_count: 27
  slug: amcards-context
layout: provider
modified: '2026-11-16'
name: AMcards
nav: Providers
network: true
overview: 'AMcards is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Appreciation-Marketing, Cards, Customer Engagement, and Software-as-a-Service.


  The AMcards catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AMcards'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: AMcards API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: amcards-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    base: 37.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 53.5
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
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
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amcards/amcards-2026-12-08T192117.png
security:
- kind: authentication
  name: AMcards Authentication
  slug: amcards-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AMcards Domain Security
  slug: amcards-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: AMcards Vulnerability Disclosure
  slug: amcards-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: amcards
tags:
- Company
- Appreciation-Marketing
- Cards
- Customer Engagement
- Software-as-a-Service
- Marketing
website: https://amcards.com/
---
