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
api_count: 4
apis:
- description: BindHQ Insurance API provides programmatic access to insurance platform features.
  name: Insurance API
  slug: insurance-api
- description: The Policies API from Bind — 2 operation(s) for policies.
  name: Bind Policies API
  slug: bind-policies-api
- description: The Quotes API from Bind — 1 operation(s) for quotes.
  name: Bind Quotes API
  slug: bind-quotes-api
- description: The Reports API from Bind — 1 operation(s) for reports.
  name: Bind Reports API
  slug: bind-reports-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/bind/plans/bind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bind-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bind/rules/bind-rules.yml
  title: ''
  type: Spectral
  url: rules/bind-rules.yml
- group: design
  href: https://artifacts.apis.io/bind/json-ld/bind-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bind-context.jsonld
- group: design
  href: https://artifacts.apis.io/bind/vocabulary/bind-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bind-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bind/data-model/bind-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bind-data-model.yml
- group: design
  href: https://artifacts.apis.io/bind/conformance/bind-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bind-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bind/llms/bind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bind-llms.txt
- group: other
  href: https://artifacts.apis.io/bind/hosts/bind-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bind-hosts.yml
- group: other
  href: https://artifacts.apis.io/bind/vendors/bind-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bind-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bind/security/bind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bindhq.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bindhq.com/portal
- group: docs
  title: ''
  type: APIReference
  url: https://www.bindhq.com/insurance-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bindhq.com/insurance-api
- group: operate
  title: ''
  type: Support
  url: https://support.bindhq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bindhq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bindhq.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bindhq.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bindhq.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/bind/terms/bind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bind/privacy/bind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bind/eligibility/bind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bind-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bind/data-license/bind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bind-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: Insurance API documentation is a JavaScript‑rendered Framer site with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://www.bindhq.com/insurance-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-28'
description: BindHQ provides a composable insurance infrastructure platform for specialty insurers, MGAs, and brokers. Their APIs enable policy administration, underwriting, rating, and data access through a headless architecture, supporting digital distribution, delegated authority operations, and integration with carrier reporting systems. The platform offers flexible, scalable solutions for managing insurance products and automating workflows via modern API-driven services.
image: https://framerusercontent.com/images/8UlogeRvnNxYazVcp56Y4cn7Zx4.png
json_schemas:
- name: PostApiV2QuotesRequest
  property_count: 4
  slug: bind-post-api-v2-quotes-request
- name: PostApiV2QuotesResponse
  property_count: 3
  slug: bind-post-api-v2-quotes-response
jsonld:
- class_count: 2
  name: Bind Context
  property_count: 7
  slug: bind-context
layout: provider
modified: '2026-09-28'
name: Bind
nav: Providers
network: true
overview: 'Bind is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Policies API, Quotes API, Reports API, and 1 more. Tagged areas include Insurance, Platform, Composable, and Specialty.


  The Bind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bind''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Bind Plans Pricing
  plan_count: 3
  slug: bind-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Bind API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: bind-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.82
  coverage:
    artifact_dirs: 23
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 22.0
    developer_ergonomics: 34.9
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 32.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bind/bind-2026-10-11T102222.png
security:
- kind: domain-security
  name: Bind Domain Security
  slug: bind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bind
tags:
- Insurance
- Platform
- Composable
- Specialty
website: https://www.bindhq.com
---
