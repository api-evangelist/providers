---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/affinity3/security/affinity3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affinity3-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fromthelobby.com/
- group: operate
  title: ''
  type: Support
  url: https://www.fromthelobby.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.fromthelobby.com/creator-application/new
- group: start
  title: ''
  type: Login
  url: https://www.fromthelobby.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fromthelobby.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fromthelobby.com/privacy
- group: commercial
  href: https://artifacts.apis.io/affinity3/plans/affinity3-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/affinity3-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/affinity3/llms/affinity3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affinity3-llms.txt
- group: operate
  href: https://artifacts.apis.io/affinity3/rate-limits/affinity3-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/affinity3-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/affinity3/terms/affinity3-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/affinity3-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/affinity3/privacy/affinity3-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/affinity3-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/affinity3/eligibility/affinity3-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/affinity3-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/affinity3/ai-preferences/affinity3-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/affinity3-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/affinity3/data-license/affinity3-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/affinity3-data-license.yml
coverage:
  checked: '2026-09-12'
  detail: Affinity Technology, Inc. ships The Lobby only as an end-user SaaS for brands and creators — there is no developer portal, API reference or api.* host on either fromthelobby.com or tryaffinity.com, and its one advertised integration is a Shopify connection configured inside the authenticated brand dashboard rather than a documented API a third party can call.
  evidence:
  - status: 404
    url: https://www.fromthelobby.com/developers
  - status: 404
    url: https://www.fromthelobby.com/api
  - status: 404
    url: https://tryaffinity.com/openapi.json
  - status: 404
    url: https://www.fromthelobby.com/.well-known/api-catalog
  - status: 200
    url: https://www.fromthelobby.com/
  reason: no-developer-program
  state: none
created: '2026-09-12'
description: 'Affinity Technology, Inc. operates The Lobby (fromthelobby.com; app at tryaffinity.com), an invite-only creator-marketing marketplace connecting direct-to-consumer brands with content creators for product seeding, paid partnerships and user-generated content. Brands stock a Creator Closet that vetted creators request from, and the platform handles standardized one-click partnership offers, contracts, Shopify-driven fulfilment and shipment tracking, deliverable reminders, a content library and social-listening reporting. The company began as Affinity, an AI personalized-fashion recommendation service for brands and retailers (San Francisco, backed by 8VC, EquityZen ticker AFFI) and pivoted the same entity and domain to the creator-marketing product. It publishes NO developer program: no portal, no API reference, no OpenAPI/GraphQL/MCP surface, no api.* host, no public code org. Its only advertised integration is a Shopify connection configured inside the authenticated brand
  dashboard.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/affinity3.png
layout: provider
modified: '2026-09-12'
name: Affinity Technology (The Lobby)
nav: Providers
network: true
overview: 'Affinity Technology (The Lobby) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Creator Economy, User Generated Content, and Marketing.


  Affinity Technology (The Lobby)''s developer surface includes support, signup flow, and 13 more developer resources.'
plans:
- name: Affinity Technology (The Lobby) Plans Pricing
  plan_count: 0
  slug: affinity3-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Affinity Technology (The Lobby) Rate Limits
  slug: affinity3-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.46
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/affinity3/affinity3-2026-10-11T093039.png
security:
- kind: domain-security
  name: Affinity Technology (The Lobby) Domain Security
  slug: affinity3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: affinity3
tags:
- Company
- Influencer Marketing
- Creator Economy
- User Generated Content
- Marketing
- E-Commerce
- Social Media
- Shopify
- Direct to Consumer
website: https://www.fromthelobby.com/
---
