---
access_model:
  confidence: medium
  label: Gated
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - https://www.markable.ai/pricing
  - https://docs-dev.markable.ai/#getting-started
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
api_count: 1
apis:
- description: Markable's visual search platform API. Index catalogs of products or styles, then search for visually similar items inside images and video. Covers catalog and catalog-item management, product search,
  name: Markable Lens API
  slug: markable-lens-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/markable/security/markable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.markable.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs-dev.markable.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs-dev.markable.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs-dev.markable.ai/#getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/markable-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://www.markable.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/markable-ai/en
- group: start
  title: ''
  type: SignUp
  url: https://app-prod.markable.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.markable.ai/privacy
- group: auth
  href: https://artifacts.apis.io/markable/authentication/markable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/markable-authentication.yml
- group: operate
  href: https://artifacts.apis.io/markable/rate-limits/markable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/markable-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/markable/errors/markable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/markable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/markable/conventions/markable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/markable-conventions.yml
- group: design
  href: https://artifacts.apis.io/markable/lifecycle/markable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/markable-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/markable/plans/markable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/markable-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/markable/packages/markable-packages.yml
  title: ''
  type: Packages
  url: packages/markable-packages.yml
- group: design
  href: https://artifacts.apis.io/markable/data-model/markable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/markable-data-model.yml
- group: design
  href: https://artifacts.apis.io/markable/conformance/markable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/markable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/markable/llms/markable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/markable-llms.txt
- group: other
  href: https://artifacts.apis.io/markable/privacy/markable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/markable-privacy-policy.yml
created: '2026-07-17'
description: Markable (markable.ai) is an all-in-one monetization platform for affiliate creators and social-commerce influencers. It turns social posts into revenue with smart affiliate deeplinks across Amazon, Target, and Walmart, a shop-in-bio storefront, storefront sync for product collections, Instagram auto-DM replies, AI-generated collages and captions, viral-product discovery, and performance analytics. It is offered as an iOS app and a desktop web app, with a creator performance/boosting program. Markable is backed by Partech. Markable also published an earlier developer product, the Markable Lens API — a visual search platform for finding products and styles inside images and video against indexed catalogs — whose reference is still publicly served at docs-dev.markable.ai. Access to that API is gated on manual developer verification, no machine-readable contract (OpenAPI/AsyncAPI/GraphQL/MCP) is published, and the API hosts it documents were not reachable when last probed.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/markable.png
layout: provider
modified: '2026-08-13'
name: Markable
nav: Providers
network: true
overview: 'Markable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Affiliate Marketing, Social Commerce, and Influencer Marketing.


  Markable''s developer surface includes documentation, API reference, getting-started guide, pricing, support, signup flow, authentication, and 14 more developer resources.'
plans:
- name: Markable Plans Pricing
  plan_count: 5
  slug: markable-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Markable Rate Limits
  slug: markable-rate-limits
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 31.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 38.4
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 30.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/markable/markable-2026-07-25T230203.png
security:
- kind: authentication
  name: Markable Authentication
  slug: markable-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Markable Domain Security
  slug: markable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: markable
tags:
- Company
- Creator Economy
- Affiliate Marketing
- Social Commerce
- Influencer Marketing
- Content Monetization
- Social Media
- Visual Search
- Computer Vision
- Product Discovery
- Image Recognition
- Video Search
website: https://www.markable.ai/
---
