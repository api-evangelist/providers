---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.westock.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.westock.io/pricing
- group: commercial
  href: https://artifacts.apis.io/westock/plans/westock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/westock-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.westock.io/resources
- group: operate
  title: ''
  type: HelpCenter
  url: https://westock.helpscoutdocs.com/
- group: operate
  title: ''
  type: Support
  url: https://westock.helpscoutdocs.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.westock.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westock.io/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.westock.io/login
- group: agent
  href: https://artifacts.apis.io/westock/llms/westock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/westock-llms.txt
- group: auth
  href: https://artifacts.apis.io/westock/security/westock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westock-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/westock/terms/westock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/westock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/westock/privacy/westock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/westock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/westock/eligibility/westock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/westock-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/westock/data-license/westock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/westock-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: WeStock runs a real first-party backend at api.westock.io that answers HTTP 401 "Unauthorized" on every path including the root, but ships nothing for developers — the marketing site has no /developers, /docs or /api page anywhere in its 92-URL sitemap, and the Help Scout knowledge base's only "API key" article is about pasting a customer's own Klaviyo key into the WeStock dashboard.
  evidence:
  - status: 401
    url: https://api.westock.io/openapi.json
  - status: 401
    url: https://api.westock.io/
  - status: 503
    url: https://api.labs.westock.io/
  - status: 200
    url: https://www.westock.io/sitemap.xml
  - status: 404
    url: https://westock.io/.well-known/agent-card.json
  - status: 404
    url: https://westock.io/llms.txt
  - status: 502
    url: https://webapi.westock.io/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'WeStock is a shopper-marketing platform that helps consumer packaged goods (CPG) brands drive product trial, build first-party retail audiences, and manage trade and shopper marketing strategy from a single dashboard. It combines digital rebates and promotional campaigns, paid social advertising (primarily Meta), in-store sampling and demos, retail media management across Amazon, Walmart, and Instacart, email/SMS automation, and influencer marketing, alongside a consumer discovery web app used by 600,000+ shoppers to browse new products. Campaign data — trials, conversions, and repeat behavior — is unified in one place. A Techstars-backed company; its entire public surface is a Webflow marketing site, a Help Scout knowledge base of product how-tos, and login-gated dashboard and consumer apps. WeStock runs a real first-party backend at api.westock.io — hardened Node/Express that answers HTTP 401 on every path including the root — but ships no developer program: no API reference,
  no OpenAPI or GraphQL schema, no SDK on any registry, no webhooks, and no API pricing. Its documented integrations run the other way: WeStock consumes Klaviyo and Attentive using keys the customer pastes into the WeStock dashboard.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/westock.png
layout: provider
modified: '2026-08-12'
name: WeStock
nav: Providers
network: true
overview: 'WeStock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopper Marketing, Consumer Packaged Goods, Retail Media, and Marketing.


  WeStock''s developer surface includes pricing, engineering blog, support, signup flow, and 11 more developer resources.'
plans:
- name: WeStock Plans Pricing
  plan_count: 3
  slug: westock-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.2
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
screenshot: https://apis.io/screenshots/westock/westock-2026-09-02T170634.png
security:
- kind: domain-security
  name: WeStock Domain Security
  slug: westock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: westock
tags:
- Company
- Shopper Marketing
- Consumer Packaged Goods
- Retail Media
- Marketing
- Rebates
- Audience Building
- Trade Promotion
- First-Party Data
- Retail
- Advertising
website: https://www.westock.io/
---
