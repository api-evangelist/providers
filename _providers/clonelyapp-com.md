---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Clonely Shopify App Agentic Access
  operation_count: 7
  slug: clonelyapp-com-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://app.clonelyapp.com/api/v1
  baseurl_source: declared
  description: The Copies API from Clonely Shopify App, for copies.
  name: Clonely Shopify App Copies API
  slug: clonelyapp-com-copies-api
- baseURL: https://app.clonelyapp.com/api/v1
  baseurl_source: declared
  description: The Products API from Clonely Shopify App, for products.
  name: Clonely Shopify App Products API
  slug: clonelyapp-com-products-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/clonelyapp-com/agentic-access/clonelyapp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clonelyapp-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clonelyapp-com/rate-limits/clonelyapp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clonelyapp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clonelyapp-com/plans/clonelyapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clonelyapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clonelyapp-com/rules/clonelyapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clonelyapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clonelyapp-com/json-ld/clonelyapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clonelyapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clonelyapp-com/vocabulary/clonelyapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clonelyapp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clonelyapp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clonelyapp-com/data-model/clonelyapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clonelyapp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/clonelyapp-com/authentication/clonelyapp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clonelyapp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/clonelyapp-com/errors/clonelyapp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clonelyapp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clonelyapp-com/conformance/clonelyapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clonelyapp-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/clonelyapp-com/hosts/clonelyapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clonelyapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/clonelyapp-com/vendors/clonelyapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clonelyapp-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clonelyapp.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/clonelyapp-com/security/clonelyapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clonelyapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clonelyapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://clonelyapp.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://clonelyapp.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://clonelyapp.com/help-center/
created: '2026-12-02'
description: Clonely provides a Shopify app that enables merchants to bulk copy products and collections between stores. It offers one‑click cloning of product details, images, variants, and SEO metadata, helping store owners scale quickly. The service includes a free trial, a user‑friendly dashboard, and integrates directly with the Shopify App Store. Documentation covers installation, usage, pricing, and a help center for support.
json_schemas:
- name: CopiedProductList
  property_count: 2
  slug: clonelyapp-com-copied-product-list
- name: CopyProductList
  property_count: 2
  slug: clonelyapp-com-copy-product-list
- name: CopyProductRequest
  property_count: 5
  slug: clonelyapp-com-copy-product-request
- name: Copy
  property_count: 16
  slug: clonelyapp-com-copy
- name: ProductCopyResponse
  property_count: 5
  slug: clonelyapp-com-product-copy-response
- name: StartCopyRequest
  property_count: 6
  slug: clonelyapp-com-start-copy-request
jsonld:
- class_count: 15
  name: Clonelyapp Com Context
  property_count: 58
  slug: clonelyapp-com-context
layout: provider
modified: '2026-12-02'
name: Clonely Shopify App
nav: Providers
network: true
overview: 'Clonely Shopify App publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Copies API and Products API. Tagged areas include Shopify, E-Commerce, Bulk‑copy, Product‑cloning, and Automation.


  The Clonely Shopify App catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clonely Shopify App''s developer surface includes authentication, documentation, pricing, support, and 15 more developer resources.'
plans:
- name: Clonely Shopify App Plans Pricing
  plan_count: 2
  slug: clonelyapp-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Clonely Shopify App Rate Limits
  slug: clonelyapp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Clonely Shopify App API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 3
  slug: clonelyapp-com-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 44.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.16
  coverage:
    artifact_dirs: 20
    catalog_earned: 76.8
    catalog_earned_first_party: 16.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 27.3
    discoverability: 62.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Clonely Shopify App Authentication
  slug: clonelyapp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clonely Shopify App Domain Security
  slug: clonelyapp-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: clonelyapp-com-run-copy-task
  slug: clonelyapp-com-run-copy-task
  url: https://artifacts.apis.io/clonelyapp-com/skills/clonelyapp-com-run-copy-task.md
slug: clonelyapp-com
tags:
- Shopify
- E-Commerce
- Bulk‑copy
- Product‑cloning
- Automation
website: https://clonelyapp.com/
---
