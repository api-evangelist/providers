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
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Bookkeep version 1, covering endpoints for accounting automation.
  name: Bookkeep API v1
  slug: bookkeep-api-v1
- baseURL: https://api.bookkeep.com
  baseurl_source: declared
  description: The Entities API from Bookkeep.com — 4 operation(s) for entities.
  name: Bookkeep.com Entities API
  slug: bookkeep-com-entities-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/bookkeep-com/plans/bookkeep-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bookkeep-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bookkeep-com/rules/bookkeep-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bookkeep-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bookkeep-com/json-ld/bookkeep-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bookkeep-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bookkeep-com/vocabulary/bookkeep-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bookkeep-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bookkeep-com/data-model/bookkeep-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bookkeep-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bookkeep-com/changelog/bookkeep-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bookkeep-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/bookkeep-com/conformance/bookkeep-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bookkeep-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bookkeep-com/llms/bookkeep-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bookkeep-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bookkeep-com/well-known/bookkeep-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bookkeep-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bookkeep-com/hosts/bookkeep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bookkeep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bookkeep-com/vendors/bookkeep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bookkeep-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bookkeep.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bookkeep.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bookkeep.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: http://www.bookkeep.com/docs
- group: start
  title: ''
  type: SignUp
  url: https://app.bookkeep.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://bookkeep.com/docs/account-setup/connecting-an-accounting-platform/categories-versus-subcategories
- group: auth
  href: https://artifacts.apis.io/bookkeep-com/security/bookkeep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bookkeep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bookkeep.com/
- group: commercial
  href: https://artifacts.apis.io/bookkeep-com/terms/bookkeep-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bookkeep-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bookkeep-com/privacy/bookkeep-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bookkeep-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bookkeep-com/eligibility/bookkeep-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bookkeep-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bookkeep-com/ai-preferences/bookkeep-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bookkeep-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bookkeep-com/data-license/bookkeep-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bookkeep-com-data-license.yml
coverage:
  checked: '2026-10-02'
  detail: Documentation pages are rendered via Docusaurus JavaScript and no OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://www.bookkeep.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-02'
description: Bookkeep.com provides accounting automation solutions for Shopify and other ecommerce platforms, offering features such as automated reconciliation, sales tax compliance, multi‑bank settlement, inventory management, and integration with various POS and marketplace systems. It targets merchants, retailers, franchises, and accounting firms, delivering a unified financial workflow across online and offline sales channels.
image: https://cdn.prod.website-files.com/687660d37bb7d201bcff3f9c/687fb3e0a874a01f16200a5a_Frame%201171275227.png
json_schemas:
- name: GetV1EntitiesResponse
  property_count: 1
  slug: bookkeep-com-get-v1-entities-response
jsonld:
- class_count: 1
  name: Bookkeep Com Context
  property_count: 1
  slug: bookkeep-com-context
layout: provider
modified: '2026-10-02'
name: Bookkeep.com
nav: Providers
network: true
overview: 'Bookkeep.com is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Entities API, and 1 more. Tagged areas include Company, Accounting, Automation, Shopify, and E-Commerce.


  The Bookkeep.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bookkeep.com''s developer surface includes changelog, pricing, documentation, signup flow, getting-started guide, and 19 more developer resources.'
plans:
- name: Bookkeep.com Plans Pricing
  plan_count: 6
  slug: bookkeep-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Bookkeep.com API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: bookkeep-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.25
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 36.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bookkeep-com/bookkeep-com-2026-11-03T122220.png
security:
- kind: domain-security
  name: Bookkeep.com Domain Security
  slug: bookkeep-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bookkeep-com
tags:
- Company
- Accounting
- Automation
- Shopify
- E-Commerce
- Integration
website: https://www.bookkeep.com/
---
