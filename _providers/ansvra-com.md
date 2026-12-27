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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Ansvra API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Ansvra API
  slug: ansvra-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/ansvra-com/plans/ansvra-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ansvra-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ansvra-com/rules/ansvra-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ansvra-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ansvra-com/json-ld/ansvra-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ansvra-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ansvra-com/vocabulary/ansvra-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ansvra-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ansvra-com/data-model/ansvra-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ansvra-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ansvra-com/changelog/ansvra-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ansvra-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/ansvra-com/conventions/ansvra-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ansvra-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ansvra-com/conventions/ansvra-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ansvra-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ansvra-com/conformance/ansvra-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ansvra-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ansvra-com/well-known/ansvra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ansvra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ansvra-com/hosts/ansvra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ansvra-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ansvra-com/vendors/ansvra-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ansvra-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ansvra.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://ansvra.com/newsroom/ansvra-launch/
- group: start
  title: ''
  type: Login
  url: https://app.ansvra.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ansvra
- group: auth
  href: https://artifacts.apis.io/ansvra-com/security/ansvra-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ansvra-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ansvra-com/security/ansvra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansvra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ansvra.com/product/ai-visibility-api/
- group: docs
  title: ''
  type: Documentation
  url: https://app.ansvra.com/documentation/customer-api
- group: commercial
  title: ''
  type: Pricing
  url: https://ansvra.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ansvra.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ansvra.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://ansvra.com/contact/
- group: docs
  title: ''
  type: Documentation
  url: https://app.ansvra.com/documentation/customer-api
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://app.ansvra.com/documentation/customer-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Ansvra provides AI‑driven visibility solutions that help brands understand how their presence appears in AI‑generated answers and content. Their platform offers tools for brand monitoring, competitor tracking, content optimization, and AI‑assisted research. Through the Ansvra AI Visibility API, developers can retrieve data on brand mentions, citations, and AI‑driven insights to integrate into dashboards, reports, and marketing workflows. The company emphasizes AI‑powered growth, offering free trials and tiered pricing for executives, SEO teams, marketers, and e‑commerce operators.
image: https://ansvra.com/assets/og/ai-visibility-api-v2.png
json_schemas:
- name: GetAccountBillingResponse
  property_count: 11
  slug: ansvra-com-get-account-billing-response
- name: GetAccountInvoicesResponse
  property_count: 19
  slug: ansvra-com-get-account-invoices-response
- name: GetProjectsProjectidProfileResponse
  property_count: 10
  slug: ansvra-com-get-projects-projectid-profile-response
- name: GetProjectsProjectidResponse
  property_count: 17
  slug: ansvra-com-get-projects-projectid-response
- name: PostProjectsRequest
  property_count: 10
  slug: ansvra-com-post-projects-request
- name: PostProjectsResponse
  property_count: 17
  slug: ansvra-com-post-projects-response
jsonld:
- class_count: 20
  name: Ansvra Com Context
  property_count: 57
  slug: ansvra-com-context
layout: provider
modified: '2026-11-22'
name: Ansvra
nav: Providers
network: true
overview: 'Ansvra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Visibility, Brand Intelligence, SEO, Marketing, and E-Commerce.


  The Ansvra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ansvra''s developer surface includes changelog, documentation, pricing, support, and 21 more developer resources.'
plans:
- name: Ansvra Plans Pricing
  plan_count: 4
  slug: ansvra-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Ansvra API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: ansvra-com-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 34.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ansvra-com/ansvra-com-2026-12-08T192311.png
security:
- kind: domain-security
  name: Ansvra Domain Security
  slug: ansvra-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ansvra Vulnerability Disclosure
  slug: ansvra-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: ansvra-com
tags:
- AI Visibility
- Brand Intelligence
- SEO
- Marketing
- E-Commerce
website: https://ansvra.com/product/ai-visibility-api/
---
