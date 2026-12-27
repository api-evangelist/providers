---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SocialRainbow provides a REST API for managing posts, accounts, and analytics. Details are described on the pricing page.
  name: SocialRainbow API
  slug: socialrainbow-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/socialrainbow-app/plans/socialrainbow-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialrainbow-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/socialrainbow-app/llms/socialrainbow-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialrainbow-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialrainbow-app/well-known/socialrainbow-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialrainbow-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialrainbow-app/hosts/socialrainbow-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialrainbow-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialrainbow-app/vendors/socialrainbow-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialrainbow-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialrainbow.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialrainbow.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://socialrainbow.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://socialrainbow.app/blog
- group: auth
  href: https://artifacts.apis.io/socialrainbow-app/security/socialrainbow-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialrainbow-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialrainbow.app/
coverage:
  checked: '2026-11-25'
  detail: The provider's documentation pages (e.g., pricing) are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://socialrainbow.app/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SocialRainbow is a social‑publishing application that integrates with AI chat platforms like ChatGPT and Claude, enabling users to create, preview, approve, and schedule posts across multiple social networks directly from their AI conversations. The service offers a 7‑day free trial, tiered pricing plans, and supports platforms such as LinkedIn, X, Threads, YouTube, TikTok, and more, aiming to streamline content distribution for AI‑generated text.
image: https://socialrainbow.app/blog/social-rainbow-blog-master.jpg
layout: provider
modified: '2026-11-24'
name: SocialRainbow
nav: Providers
network: true
overview: 'SocialRainbow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Artificial Intelligence, Publishing, and Automation.


  SocialRainbow''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: SocialRainbow Plans Pricing
  plan_count: 2
  slug: socialrainbow-app-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SocialRainbow Domain Security
  slug: socialrainbow-app-domain-security
  summary_line: TLSv1.3
slug: socialrainbow-app
tags:
- Company
- Social
- Artificial Intelligence
- Publishing
- Automation
- Marketing
website: https://socialrainbow.app/
---
