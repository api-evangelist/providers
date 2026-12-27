---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Superfiliate API provides endpoints for partners to manage creators, campaigns, conversions, and webhooks.
  name: Superfiliate API
  slug: superfiliate-api-2
- baseURL: https://api.superfiliate.com
  baseurl_source: declared
  description: Superfiliate API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Superfiliate API
  slug: superfiliate-api
artifact_total: 14
asyncapis:
- description: ''
  name: Superfiliate Webhooks
  slug: superfiliate-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/superfiliate/rate-limits/superfiliate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superfiliate-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/superfiliate/rules/superfiliate-rules.yml
  title: ''
  type: Spectral
  url: rules/superfiliate-rules.yml
- group: design
  href: https://artifacts.apis.io/superfiliate/json-ld/superfiliate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superfiliate-context.jsonld
- group: design
  href: https://artifacts.apis.io/superfiliate/vocabulary/superfiliate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superfiliate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/superfiliate/asyncapi/superfiliate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/superfiliate-webhooks.yml
- group: design
  href: https://artifacts.apis.io/superfiliate/data-model/superfiliate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superfiliate-data-model.yml
- group: design
  href: https://artifacts.apis.io/superfiliate/conventions/superfiliate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superfiliate-conventions.yml
- group: auth
  href: https://artifacts.apis.io/superfiliate/authentication/superfiliate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superfiliate-authentication.yml
- group: design
  href: https://artifacts.apis.io/superfiliate/conformance/superfiliate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superfiliate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superfiliate/llms/superfiliate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superfiliate-llms.txt
- group: agent
  href: https://artifacts.apis.io/superfiliate/well-known/superfiliate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superfiliate-well-known.yml
- group: other
  href: https://artifacts.apis.io/superfiliate/hosts/superfiliate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/superfiliate-hosts.yml
- group: other
  href: https://artifacts.apis.io/superfiliate/vendors/superfiliate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/superfiliate-vendors.yml
- group: build
  href: https://artifacts.apis.io/superfiliate/packages/superfiliate-packages.yml
  title: ''
  type: SDKs
  url: packages/superfiliate-packages.yml
- group: build
  href: https://artifacts.apis.io/superfiliate/packages/superfiliate-packages.yml
  title: ''
  type: Packages
  url: packages/superfiliate-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.superfiliate.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superfiliate.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superfiliate.com/pricing
- group: start
  title: ''
  type: Login
  url: https://auth.superfiliate.com/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superfiliate.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superfiliate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.superfiliate.com</span
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Superfiliate
- group: auth
  href: https://artifacts.apis.io/superfiliate/security/superfiliate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superfiliate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.superfiliate.com/
coverage:
  checked: '2026-12-22'
  detail: Documentation is public but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved.
  evidence:
  - status: 404
    url: https://api.superfiliate.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Superfiliate provides an end‑to‑end platform that unifies influencer, affiliate and referral programs. It offers tools for creator discovery, automated onboarding, payout management, gifting, meta‑ads integration, and detailed analytics. Brands can run campaigns across Shopify, Meta, TikTok and other channels, leveraging AI‑driven insights and customizable landing pages to scale creator‑led growth.
image: https://cdn.prod.website-files.com/633dd95841f93492e857d508/6a75ec7add8ada2c35023d31_SF_OpenGraph_2026.png
json_schemas:
- name: GetApiV1GiftingRewardsResponse
  property_count: 10
  slug: superfiliate-get-api-v1-gifting-rewards-response
- name: PostApiDryRunV1OrdersResponse
  property_count: 10
  slug: superfiliate-post-api-dry-run-v1-orders-response
- name: PostApiDryRunV1ProductsResponse
  property_count: 9
  slug: superfiliate-post-api-dry-run-v1-products-response
- name: PostApiV1GiftingRewardsGiftingrewardidDeliverResponse
  property_count: 10
  slug: superfiliate-post-api-v1-gifting-rewards-giftingrewardid-deliver-response
- name: PostApiV1GiftingRewardsGiftingrewardidFulfillResponse
  property_count: 10
  slug: superfiliate-post-api-v1-gifting-rewards-giftingrewardid-fulfill-response
- name: PostApiV1OrdersResponse
  property_count: 10
  slug: superfiliate-post-api-v1-orders-response
jsonld:
- class_count: 31
  name: Superfiliate Context
  property_count: 0
  slug: superfiliate-context
layout: provider
modified: '2026-12-22'
name: Superfiliate
nav: Providers
network: true
overview: 'Superfiliate is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Influencer Marketing, Affiliate Marketing, Creator Management, Shopify Integration, and Meta Ads.


  The Superfiliate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Superfiliate''s developer surface includes authentication, pricing, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 13
rate_limits:
- limit_count: 2
  name: Superfiliate Rate Limits
  slug: superfiliate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Superfiliate API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: superfiliate-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 39.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.58
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Superfiliate Authentication
  slug: superfiliate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Superfiliate Domain Security
  slug: superfiliate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superfiliate
tags:
- Influencer Marketing
- Affiliate Marketing
- Creator Management
- Shopify Integration
- Meta Ads
- TikTok Shop
website: https://www.superfiliate.com/
---
