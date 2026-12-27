---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Skeepers Agentic Access
  operation_count: 6
  slug: skeepers-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://verified-reviews.api.skeepers.io
  baseurl_source: declared
  description: Access brand and shop reviews and their aggregated ratings.
  name: Skeepers Brand Reviews API
  slug: skeepers-brand-reviews-api
- baseURL: https://verified-reviews.api.skeepers.io
  baseurl_source: declared
  description: 'Access product reviews and their aggregated ratings. ## Integration Best Practices For optimal performance, we recommend syncing review data to your local system rather than making direct API calls. *'
  name: Skeepers Product Reviews API
  slug: skeepers-product-reviews-api
- baseURL: https://verified-reviews.api.skeepers.io
  baseurl_source: declared
  description: Submit purchase events (online and in-store purchases) to trigger review invitations.
  name: Skeepers Purchase Events API
  slug: skeepers-purchase-events-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/skeepers/agentic-access/skeepers-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skeepers-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skeepers/rate-limits/skeepers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skeepers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skeepers/plans/skeepers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skeepers-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skeepers/rules/skeepers-rules.yml
  title: ''
  type: Spectral
  url: rules/skeepers-rules.yml
- group: design
  href: https://artifacts.apis.io/skeepers/json-ld/skeepers-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skeepers-context.jsonld
- group: design
  href: https://artifacts.apis.io/skeepers/vocabulary/skeepers-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skeepers-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skeepers/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skeepers/data-model/skeepers-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skeepers-data-model.yml
- group: design
  href: https://artifacts.apis.io/skeepers/conventions/skeepers-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skeepers-conventions.yml
- group: operate
  href: https://artifacts.apis.io/skeepers/lifecycle/skeepers-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skeepers-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skeepers/lifecycle/skeepers-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skeepers-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skeepers/errors/skeepers-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skeepers-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skeepers/conformance/skeepers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skeepers-conformance.yml
- group: other
  href: https://artifacts.apis.io/skeepers/overlays/skeepers-verified-reviews-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skeepers-verified-reviews-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/skeepers/hosts/skeepers-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skeepers-hosts.yml
- group: build
  href: https://artifacts.apis.io/skeepers/integrations/skeepers-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/skeepers-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skeepers/vendors/skeepers-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skeepers-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skeepers/authentication/skeepers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skeepers-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skeepers/scopes/skeepers-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skeepers-scopes.yml
- group: auth
  href: https://artifacts.apis.io/skeepers/security/skeepers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skeepers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skeepers.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.skeepers.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.skeepers.io/verified-reviews
- group: operate
  title: ''
  type: HelpCenter
  url: https://skeepers.io/help-center/
- group: company
  title: ''
  type: Blog
  url: https://skeepers.io/blog/
- group: start
  title: ''
  type: Login
  url: https://signin.skeepers.io/?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skeepers.io/terms-of-services-eu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skeepers.io/privacy-cookie-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skeepers/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Skeepersgroup
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCwWEg2DJhGkHoCGjHXQgVUw
created: '2026-12-21'
description: Skeepers (Skeepers Group) is a European AI-powered user-generated content (UGC) company, founded in 2019, that helps brands turn authentic consumer voices into trust, visibility and growth. It operates two business units, Skeepers Influence & Communities (creator and influencer marketing, product gifting and seeding, brand communities) and Verified Reviews (ratings and reviews, formerly Avis Vérifiés). Its public Verified Reviews API, documented on the Skeepers Developer Portal, retrieves product and brand reviews and ratings and lets merchants share online and in-store purchase events, secured with OAuth 2.0 client credentials.
image: https://developers.skeepers.io/skeepers-icon_blue.svg
json_schemas:
- name: BrandRating
  property_count: 7
  slug: skeepers-brand-rating
- name: BrandReview
  property_count: 17
  slug: skeepers-brand-review
- name: ProductRating
  property_count: 10
  slug: skeepers-product-rating
- name: ProductReview
  property_count: 30
  slug: skeepers-product-review
- name: Products
  property_count: 4
  slug: skeepers-products
- name: Purchase Event Schema
  property_count: 14
  slug: skeepers-purchase-event-schema
jsonld:
- class_count: 14
  name: Skeepers Context
  property_count: 92
  slug: skeepers-context
layout: provider
modified: '2026-12-24'
name: Skeepers
nav: Providers
network: true
overview: 'Skeepers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Brand Reviews API, Product Reviews API, and Purchase Events API. Tagged areas include Company, User Generated Content, Ratings and Reviews, Influencer Marketing, and Creator Marketing.


  The Skeepers catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skeepers'' developer surface includes authentication, documentation, engineering blog, YouTube channel, and 27 more developer resources.'
plans:
- name: Skeepers Plans Pricing
  plan_count: 1
  slug: skeepers-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Skeepers Rate Limits
  slug: skeepers-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Skeepers API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: skeepers-rules
scopes:
- name: Skeepers Scopes
  scope_count: 5
  slug: skeepers-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.88
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 83.0
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Skeepers Authentication
  slug: skeepers-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Skeepers Domain Security
  slug: skeepers-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: get-brand-reputation
  slug: skeepers-get-brand-reputation
  url: https://artifacts.apis.io/skeepers/skills/skeepers-get-brand-reputation.md
- name: submit-purchase-events
  slug: skeepers-submit-purchase-events
  url: https://artifacts.apis.io/skeepers/skills/skeepers-submit-purchase-events.md
- name: sync-product-reviews
  slug: skeepers-sync-product-reviews
  url: https://artifacts.apis.io/skeepers/skills/skeepers-sync-product-reviews.md
slug: skeepers
tags:
- Company
- User Generated Content
- Ratings and Reviews
- Influencer Marketing
- Creator Marketing
- Brand Communities
- Marketing
- E-Commerce
website: https://skeepers.io/
---
