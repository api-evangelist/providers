---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
- group: commercial
  href: https://artifacts.apis.io/commerceiq/plans/commerceiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commerceiq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/commerceiq/rate-limits/commerceiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commerceiq-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/commerceiq/security/commerceiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commerceiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.commerceiq.ai/
- group: agent
  href: https://artifacts.apis.io/commerceiq/llms/commerceiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commerceiq-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.commerceiq.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commerceiq.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.commerceiq.ai/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.commerceiq.ai/faqs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commerceiq/
- group: build
  href: https://artifacts.apis.io/commerceiq/packages/commerceiq-packages.yml
  title: ''
  type: Packages
  url: packages/commerceiq-packages.yml
- group: design
  href: https://artifacts.apis.io/commerceiq/conformance/commerceiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commerceiq-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.commerceiq.ai/faqs
- group: other
  href: https://artifacts.apis.io/commerceiq/privacy/commerceiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commerceiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commerceiq/compliance/commerceiq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/commerceiq-compliance.yml
coverage:
  checked: '2026-08-12'
  detail: CommerceIQ ships only a login-gated enterprise application — *.commerceiq.ai is a wildcard that 302s api., docs. and developer. to the marketing site, so there is no developer host at all, and the company's own FAQ describes consuming the Instacart and Amazon APIs rather than publishing one.
  evidence:
  - status: 302
    url: https://developer.commerceiq.ai/
  - status: 302
    url: https://api.commerceiq.ai/openapi.json
  - status: 404
    url: https://my.commerceiq.ai/openapi.json
  - status: 404
    url: https://www.commerceiq.ai/.well-known/agent-card.json
  - status: 200
    url: https://www.commerceiq.ai/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: CommerceIQ is an AI-powered ecommerce platform that helps consumer brands win in algorithmic retail across sales, digital shelf, retail media, and content execution. Its unified platform, Ally AI, packages four AI agents (Content, Shelf, Media, and Sales) that optimize product content and SEO, monitor digital-shelf availability and search rankings across 1,450+ retailers globally, manage and automate retail media bidding and spend, and forecast and execute sales strategy from Amazon and Walmart to Instacart and Criteo. Founded in 2019, CommerceIQ serves enterprise brands including PepsiCo, P&G, Coca-Cola, and Colgate-Palmolive, and is backed by Insight Partners, SoftBank Vision Fund, and Trinity Ventures. The company operates as a managed enterprise platform and does not publish a public self-service API or developer portal.
image: https://djijnrz4nj20x.cloudfront.net/2026/07/opengraph-v2-a81c0ced.png
layout: provider
modified: '2026-08-12'
name: CommerceIQ
nav: Providers
network: true
overview: 'CommerceIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail Media, Digital Shelf, and Artificial Intelligence.


  CommerceIQ''s developer surface includes engineering blog, support, FAQ, and 12 more developer resources.'
plans:
- name: CommerceIQ Plans Pricing
  plan_count: 0
  slug: commerceiq-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: CommerceIQ Rate Limits
  slug: commerceiq-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commerceiq/commerceiq-2026-07-25T210126.png
security:
- kind: domain-security
  name: CommerceIQ Domain Security
  slug: commerceiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commerceiq
tags:
- Company
- E-Commerce
- Retail Media
- Digital Shelf
- Artificial Intelligence
- Retail
- Analytics
- Marketing
website: https://www.commerceiq.ai/
---
