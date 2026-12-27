---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
    consent_identity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The live REST surface behind SideChef's embeddable partner widgets. Observed endpoints include /v3/widget/recipes/ (shoppable recipe lookup and cart hand-off) and /v3/widget/events/ (widget telemetry)
  name: SideChef Widget API (v3)
  slug: widget-api
- description: 'A partner-embeddable JavaScript component that turns a recipe ingredient list on a partner site into a multi-retailer add-to-cart experience (Walmart, Target, Amazon Fresh, Instacart). Integration is '
  name: SideChef Shoppable Button
  slug: shoppable-button
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.sidechef.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sidechef.com/business/
- group: docs
  title: ''
  type: Documentation
  url: https://business.sidechef.com/sb-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://business.sidechef.com/sb-documentation
- group: operate
  title: ''
  type: Support
  url: https://www.sidechef.com/business/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.sidechef.com/business/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sidechef.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sidechef.com/privacy-policy/
- group: operate
  href: https://artifacts.apis.io/sidechef/lifecycle/sidechef-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sidechef-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sidechef/lifecycle/sidechef-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sidechef-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sidechef/changelog/sidechef-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sidechef-changelog.yml
- group: design
  href: https://artifacts.apis.io/sidechef/components/sidechef-components.yml
  title: ''
  type: Components
  url: components/sidechef-components.yml
- group: auth
  href: https://artifacts.apis.io/sidechef/authentication/sidechef-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sidechef-authentication.yml
- group: design
  href: https://artifacts.apis.io/sidechef/conventions/sidechef-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sidechef-conventions.yml
- group: design
  href: https://artifacts.apis.io/sidechef/errors/sidechef-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sidechef-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sidechef/conformance/sidechef-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sidechef-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sidechef/plans/sidechef-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sidechef-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sidechef/rate-limits/sidechef-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sidechef-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/sidechef/packages/sidechef-packages.yml
  title: ''
  type: Packages
  url: packages/sidechef-packages.yml
- group: agent
  href: https://artifacts.apis.io/sidechef/llms/sidechef-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sidechef-llms.txt
- group: auth
  href: https://artifacts.apis.io/sidechef/security/sidechef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidechef-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sidechef/terms/sidechef-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sidechef-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sidechef/privacy/sidechef-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sidechef-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sidechef/eligibility/sidechef-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sidechef-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sidechef/data-license/sidechef-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sidechef-data-license.yml
created: '2026-08-27'
description: 'SideChef is a food-technology company that licenses recipe content, shoppable-commerce and recipe-AI infrastructure to food brands, grocery retailers, food media publishers and kitchen-appliance makers. Its consumer cooking platform doubles as a B2B platform whose partner-facing surface is delivered three ways: embeddable JavaScript components (the Shoppable Recipe Button, Recipe Recommendation Row, RecipeAdapt personalization widget and an on-site recipe chat), a hosted Recipe Management System, and partner APIs such as the Recipe Recommendation API and RecipeAdapt. The underlying v3 REST surface is live at www.sidechef.com and the widget-delivery host www.scgrocery.net, but it is authenticated per partner and SideChef publishes no OpenAPI, developer portal or public API reference; the only public technical documentation is the Shoppable Button integration guide, and API access runs through a contact-sales motion.'
image: https://cdn.prod.website-files.com/63b6aab1b5182398d5ad85ad/67bd6fdbf07c15c096431062_Bannerimg-1.png
layout: provider
modified: '2026-08-27'
name: SideChef
nav: Providers
network: true
overview: 'SideChef is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Recipes, Retail, and Grocery.


  SideChef''s developer surface includes documentation, API reference, support, engineering blog, changelog, authentication, and 19 more developer resources.'
plans:
- name: SideChef Plans Pricing
  plan_count: 0
  slug: sidechef-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: SideChef Rate Limits
  slug: sidechef-rate-limits
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 27.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.75
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 27.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sidechef/sidechef-2026-09-02T155353.png
security:
- kind: authentication
  name: SideChef Authentication
  slug: sidechef-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SideChef Domain Security
  slug: sidechef-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sidechef
tags:
- Company
- Food
- Recipes
- Retail
- Grocery
- Commerce
- Advertising
- Content
- Widgets
- Artificial Intelligence
- Nutrition
- Media
website: https://www.sidechef.com/
---
