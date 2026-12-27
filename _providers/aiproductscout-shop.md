---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Endpoints for merchants and AI developers: connect agents over MCP, publish a product feed, and check AI visibility programmatically.'
  name: Shop2LLM API
  slug: shop2llm-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aiproductscout-shop/plans/aiproductscout-shop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiproductscout-shop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiproductscout-shop/conformance/aiproductscout-shop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiproductscout-shop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiproductscout-shop/llms/aiproductscout-shop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiproductscout-shop-llms.txt
- group: other
  href: https://artifacts.apis.io/aiproductscout-shop/hosts/aiproductscout-shop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiproductscout-shop-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiproductscout-shop/vendors/aiproductscout-shop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiproductscout-shop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aiproductscout-shop/security/aiproductscout-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiproductscout-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiproductscout.shop/
- group: docs
  title: ''
  type: Documentation
  url: https://aiproductscout.shop/fincore/v1/page/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aiproductscout.shop/fincore/v1/page/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://aiproductscout.shop/fincore/v1/page/prolanding
- group: company
  title: ''
  type: Blog
  url: https://aiproductscout.shop/fincore/v1/page/blog/index
- group: commercial
  title: ''
  type: Pricing
  url: https://aiproductscout.shop/fincore/v1/page/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiproductscout.shop/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiproductscout.shop/privacy
- group: other
  href: https://artifacts.apis.io/aiproductscout-shop/privacy/aiproductscout-shop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiproductscout-shop-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://aiproductscout.shop/fincore/v1/page/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Shop2LLM provides a SaaS solution that makes e‑commerce stores discoverable to AI assistants such as ChatGPT, Claude, Gemini and Perplexity. It offers automatic llms.txt generation, JSON‑LD product schema, AI crawler detection, and analytics on AI‑driven traffic. The platform supports WordPress, Shopify, Magento and other platforms, with a free tier and a Pro tier at $9/month offering multi‑platform AI visibility, advanced tools, and MCP API access.
layout: provider
modified: '2026-11-01'
name: Shop2LLM
nav: Providers
network: true
overview: 'Shop2LLM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Software-as-a-Service, E-Commerce, Marketing, and Visibility.


  Shop2LLM''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Shop2LLM Plans Pricing
  plan_count: 3
  slug: aiproductscout-shop-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 25.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiproductscout-shop/aiproductscout-shop-2026-12-08T092505.png
security:
- kind: domain-security
  name: Shop2LLM Domain Security
  slug: aiproductscout-shop-domain-security
  summary_line: TLSv1.3
slug: aiproductscout-shop
tags:
- Artificial Intelligence
- Software-as-a-Service
- E-Commerce
- Marketing
- Visibility
website: https://aiproductscout.shop/
---
