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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing campaigns, creators, collaborations and deliverables. Provides endpoints for campaigns, creators, collaborations, deliverables, conversions and webhook signing.
  name: Limurse API
  slug: limurse-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/limurse-ai/plans/limurse-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/limurse-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://limurse.ai/security-policy
- group: agent
  href: https://artifacts.apis.io/limurse-ai/llms/limurse-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limurse-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/limurse-ai/well-known/limurse-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/limurse-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/limurse-ai/well-known/limurse-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limurse-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/limurse-ai/hosts/limurse-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limurse-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/limurse-ai/vendors/limurse-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/limurse-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://limurse.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://limurse.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://limurse.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://limurse.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://limurse.ai/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://limurse.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://limurse.ai/blog
- group: auth
  href: https://artifacts.apis.io/limurse-ai/security/limurse-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/limurse-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limurse-ai/security/limurse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limurse-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://limurse.ai/
coverage:
  checked: '2026-11-17'
  detail: The provider's developer portal describes the API but no OpenAPI/AsyncAPI/GraphQL spec is publicly available; attempts to fetch common spec URLs returned 401 or 404.
  evidence:
  - status: 401
    url: https://api.limurse.ai/openapi.json
  - status: 200
    url: https://limurse.ai/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Limurse is an influencer marketing platform that connects brands with creators, offering tools to find, book, and pay creators. The service provides campaign brief creation, approval workflows, usage rights management, compliance tracking, and performance analytics, all in one place. Brands can browse creators by niche, location, and audience, while creators can join the marketplace to receive paid collaborations.
image: https://limurse.ai/assets/images/og/banner-og.jpg
layout: provider
modified: '2026-11-17'
name: Limurse
nav: Providers
network: true
overview: 'Limurse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Influencer Marketing, Creator Marketplace, Brand Collaboration, Campaign Management, and UGC.


  Limurse''s developer surface includes pricing, getting-started guide, engineering blog, and 14 more developer resources.'
plans:
- name: Limurse Plans Pricing
  plan_count: 3
  slug: limurse-ai-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 26.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limurse-ai/limurse-ai-2026-12-08T224739.png
security:
- kind: domain-security
  name: Limurse Domain Security
  slug: limurse-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Limurse Vulnerability Disclosure
  slug: limurse-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: limurse-ai
tags:
- Influencer Marketing
- Creator Marketplace
- Brand Collaboration
- Campaign Management
- UGC
website: https://limurse.ai/
---
