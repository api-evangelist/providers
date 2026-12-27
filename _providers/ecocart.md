---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EcoCart's developer API for programmatic integration of climate contributions, shipping protection, and sustainable-checkout features. The API reference is hosted on Stoplight.
  name: EcoCart API
  slug: ecocart-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ecocart/security/ecocart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecocart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecocart.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.ecocart.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.ecocart.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.ecocart.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://ecocart.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://ecocart.io/resources/articles
- group: operate
  title: ''
  type: Support
  url: https://support.ecocart.io/knowledge
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ecocart.io/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecocart.io/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://ecocart.io/request-a-demo/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ecocart-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ecocart.io/
- group: design
  href: https://artifacts.apis.io/ecocart/lifecycle/ecocart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ecocart-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/ecocart/packages/ecocart-packages.yml
  title: ''
  type: Packages
  url: packages/ecocart-packages.yml
- group: design
  href: https://artifacts.apis.io/ecocart/components/ecocart-components.yml
  title: ''
  type: Components
  url: components/ecocart-components.yml
- group: agent
  href: https://artifacts.apis.io/ecocart/well-known/ecocart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecocart-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ecocart/llms/ecocart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecocart-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ecocart/terms/ecocart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ecocart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ecocart/privacy/ecocart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecocart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ecocart/eligibility/ecocart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ecocart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ecocart/ai-preferences/ecocart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ecocart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ecocart/data-license/ecocart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ecocart-data-license.yml
created: '2026-07-17'
description: EcoCart is a sustainable-commerce platform that embeds climate contributions, shipping protection, and returns management directly into the e-commerce checkout experience. It lets merchants calculate and offset the carbon footprint of orders, offer package protection, provide returns and cashback incentives, and communicate their sustainability story across the customer journey. EcoCart reports helping over 2,000 merchants mitigate more than 400 million pounds of greenhouse gases. The platform integrates with major e-commerce systems and exposes a developer API (hosted on Stoplight at api.ecocart.io) plus a first-party React component library for embedding sustainable-checkout surfaces into storefronts. EcoCart is backed by 500 Global.
image: https://ecocart.io/favicon.ico
layout: provider
modified: '2026-07-19'
name: EcoCart
nav: Providers
network: true
overview: 'EcoCart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainability, Carbon Offsets, E-Commerce, and Climate.


  EcoCart''s developer surface includes documentation, API reference, pricing, engineering blog, support, signup flow, and 17 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 23.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 21.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ecocart/ecocart-2026-07-25T212756.png
security:
- kind: domain-security
  name: EcoCart Domain Security
  slug: ecocart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ecocart
tags:
- Company
- Sustainability
- Carbon Offsets
- E-Commerce
- Climate
- Checkout
- Shipping Protection
- Returns
website: https://ecocart.io
---
