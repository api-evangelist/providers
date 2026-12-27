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
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for SellerMate AI providing query capabilities.
  name: SellerMate AI GraphQL API
  slug: sellermate-ai-graphql-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sellermate-ai/plans/sellermate-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sellermate-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sellermate-ai/llms/sellermate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sellermate-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sellermate-ai/well-known/sellermate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sellermate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sellermate-ai/hosts/sellermate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sellermate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sellermate-ai/vendors/sellermate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sellermate-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sellermate.ai/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.sellermate.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sellermate.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sellermate.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sellermate.ai/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sellermate.ai/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.sellermate.ai/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sellermate.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sellermate.ai</p
- group: docs
  title: ''
  type: APIReference
  url: https://www.sellermate.ai/api-docs
- group: auth
  href: https://artifacts.apis.io/sellermate-ai/security/sellermate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sellermate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sellermate.ai/
created: '2026-11-24'
description: SellerMate is an AI‑powered platform that automates Amazon advertising in real time. It continuously adjusts bids by the hour, cutting waste and improving campaign performance without manual intervention. The service integrates with Amazon Ads, providing a dashboard and tools for sellers to optimize spend, increase visibility, and grow sales through automated, data‑driven decisions.
image: https://6ymjgu7uxebqgehr.public.blob.vercel-storage.com/home-hero-1200x630.png
layout: provider
modified: '2026-11-24'
name: SellerMate
nav: Providers
network: true
overview: 'SellerMate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Artificial Intelligence, Automation, Amazon, and E-Commerce.


  SellerMate''s developer surface includes pricing, getting-started guide, changelog, engineering blog, documentation, API reference, and 11 more developer resources.'
plans:
- name: SellerMate Plans Pricing
  plan_count: 4
  slug: sellermate-ai-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SellerMate Domain Security
  slug: sellermate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sellermate-ai
tags:
- Advertising
- Artificial Intelligence
- Automation
- Amazon
- E-Commerce
website: https://sellermate.ai/
---
