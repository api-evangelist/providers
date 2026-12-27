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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/biddeed-ai/plans/biddeed-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/biddeed-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/biddeed-ai/llms/biddeed-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biddeed-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/biddeed-ai/well-known/biddeed-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/biddeed-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/biddeed-ai/well-known/biddeed-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biddeed-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/biddeed-ai/hosts/biddeed-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biddeed-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/biddeed-ai/vendors/biddeed-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biddeed-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biddeed.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://biddeed.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://biddeed.ai/sign-up
- group: auth
  title: ''
  type: Security
  url: https://biddeed.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biddeed.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://biddeed.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://biddeed.ai/blog
- group: auth
  href: https://artifacts.apis.io/biddeed-ai/security/biddeed-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/biddeed-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/biddeed-ai/security/biddeed-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biddeed-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biddeed.ai/
- group: commercial
  href: https://artifacts.apis.io/biddeed-ai/terms/biddeed-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biddeed-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biddeed-ai/privacy/biddeed-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biddeed-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biddeed-ai/eligibility/biddeed-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biddeed-ai-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: The site provides no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://biddeed.ai/
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: BidDeed.AI provides AI‑powered foreclosure and tax deed intelligence across all 67 Florida counties. The platform offers real‑time property record searches, auction forecasts, zoning analysis, and automated alerts for investors and professionals seeking to acquire distressed real‑estate assets.
image: https://biddeed.ai/opengraph-image?42c8d658df92f9dd
layout: provider
modified: '2026-11-02'
name: BidDeed.AI
nav: Providers
network: true
overview: 'BidDeed.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Artificial Intelligence, Foreclosure, Tax Deed, and Florida.


  BidDeed.AI''s developer surface includes support, signup flow, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: BidDeed.AI Plans Pricing
  plan_count: 7
  slug: biddeed-ai-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 23.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BidDeed.AI Domain Security
  slug: biddeed-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: BidDeed.AI Vulnerability Disclosure
  slug: biddeed-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: biddeed-ai
tags:
- Real Estate
- Artificial Intelligence
- Foreclosure
- Tax Deed
- Florida
website: https://biddeed.ai/
---
