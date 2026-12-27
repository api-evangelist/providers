---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://getrepeat.io/product/pricing
  - https://apps.shopify.com/repeat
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Repeat Integration Events
  slug: repeat-integration-events
common:
- group: auth
  href: https://artifacts.apis.io/repeat/security/repeat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repeat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrepeat.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getrepeat.io/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.getrepeat.io/en
- group: operate
  title: ''
  type: Support
  url: https://docs.getrepeat.io/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://getrepeat.io/product/pricing
- group: commercial
  href: https://artifacts.apis.io/repeat/plans/repeat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/repeat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/repeat/rate-limits/repeat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/repeat-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/repeat/llms/repeat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repeat-llms.txt
- group: build
  href: https://artifacts.apis.io/repeat/asyncapi/repeat-integration-events.yml
  title: ''
  type: Integrations
  url: asyncapi/repeat-integration-events.yml
- group: build
  title: ''
  type: Integrations
  url: https://getrepeat.io/integrations
- group: design
  href: https://artifacts.apis.io/repeat/data-model/repeat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/repeat-data-model.yml
- group: design
  href: https://artifacts.apis.io/repeat/components/repeat-components.yml
  title: ''
  type: Components
  url: components/repeat-components.yml
- group: other
  title: ''
  type: UseCases
  url: https://connect.stamped.io/plays-library
- group: start
  title: ''
  type: Demo
  url: https://stamped.io/request-demo
- group: company
  title: ''
  type: Newsletter
  url: https://repeat.substack.com/
- group: company
  title: ''
  type: Blog
  url: https://website.stamped.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getrepeat.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getrepeat.io/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/repeat/terms/repeat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/repeat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/repeat/privacy/repeat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/repeat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/repeat/eligibility/repeat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/repeat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/repeat/ai-preferences/repeat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/repeat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/repeat/data-license/repeat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/repeat-data-license.yml
created: '2026-07-17'
description: 'Repeat is a lifecycle and retention marketing platform for consumer packaged goods (CPG) and e-commerce brands, now operated as a product of Stamped. It connects to a brand''s Shopify store to ingest historical and incoming orders, predicts replenishment and reorder "Moments" for each customer, and automates personalized post-purchase campaigns across email, SMS, and direct mail. Repeat surfaces product predictions as reusable components inside Klaviyo, Postscript, and Attentive flows, and generates events that enrich customer profiles for segmentation and personalization. Founded in 2018 in Venice, California by Kim Stiefel and Sarah Wissel and backed by Battery Ventures and Techstars, Repeat is documented through a customer-facing Help Center rather than a public developer API or portal. It publishes no OpenAPI, GraphQL schema or developer console, but it does document a real integration surface in detail: five named lifecycle "Moment" events with typed payloads, a set of
  customer profile properties written into Klaviyo, and a parameterized hosted Personalized Cart URL that carries the reorder experience into email, SMS and printed QR codes.'
image: https://assets.super.so/18f07db5-d58c-4144-a891-0df945119dae/uploads/cover/d2af8d52-6fe3-4645-bfb2-364ede5549e8.png
layout: provider
modified: '2026-08-13'
name: Repeat
nav: Providers
network: true
overview: 'Repeat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Lifecycle Marketing, Retention, and E-Commerce.


  The Repeat catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Repeat''s developer surface includes documentation, support, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Repeat Plans Pricing
  plan_count: 2
  slug: repeat-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Repeat Rate Limits
  slug: repeat-rate-limits
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 30.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 29.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/repeat/repeat-2026-09-02T153448.png
security:
- kind: domain-security
  name: Repeat Domain Security
  slug: repeat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: repeat
tags:
- Company
- Marketing
- Lifecycle Marketing
- Retention
- E-Commerce
- Customer Data
- Shopify
- Consumer Packaged Goods
website: https://getrepeat.io/
---
