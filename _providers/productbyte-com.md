---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ProductByte API for managing social posts, projects, and assets.
  name: ProductByte API
  slug: productbyte-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/productbyte-com/plans/productbyte-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/productbyte-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/productbyte-com/vocabulary/productbyte-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/productbyte-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/productbyte-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/productbyte-com/conformance/productbyte-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/productbyte-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/productbyte-com/llms/productbyte-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/productbyte-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/productbyte-com/well-known/productbyte-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/productbyte-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/productbyte-com/hosts/productbyte-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/productbyte-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/productbyte-com/vendors/productbyte-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/productbyte-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/productbyte-com/authentication/productbyte-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/productbyte-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/productbyte-com/security/productbyte-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/productbyte-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://productbyte.com/
- group: docs
  title: ''
  type: Documentation
  url: https://productbyte.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://productbyte.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://productbyte.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://productbyte.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://productbyte.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://productbyte.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://productbyte.com/privacy
created: '2026-11-21'
description: ProductByte provides an AI‑driven platform that helps e‑commerce brands grow by automating campaign creation, creative studio assets, product sync across marketplaces, and insights analytics. The service integrates with major platforms such as Shopify, WooCommerce, Magento, Google Merchant Center, and advertising channels like Google Ads, Meta, TikTok, and Pinterest. Users can interact via chat agents on Slack, Telegram, or directly through ChatGPT and Claude, enabling a conversational commerce experience. ProductByte aims to streamline product feed management, advertising, and performance reporting for online retailers.
image: https://productbyte.com/og/en/home.jpg
layout: provider
modified: '2026-11-21'
name: ProductByte
nav: Providers
network: true
overview: 'ProductByte is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Campaign Management, Creative Studio, Marketplace Sync, E‑commerce Insights, and Integration.


  ProductByte''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 12 more developer resources.'
plans:
- name: ProductByte Plans Pricing
  plan_count: 3
  slug: productbyte-com-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 31.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.15
  coverage:
    artifact_dirs: 14
    catalog_earned: 50.3
    catalog_earned_first_party: 12.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    conformance: first-party
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ProductByte Authentication
  slug: productbyte-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ProductByte Domain Security
  slug: productbyte-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: productbyte-com
tags:
- Campaign Management
- Creative Studio
- Marketplace Sync
- E‑commerce Insights
- Integration
- Agentic Commerce
website: https://productbyte.com/
---
