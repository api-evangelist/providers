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
- description: BuzzSearch AI provides AI‑enhanced search capabilities.
  name: BuzzSearch AI
  slug: buzzsearch-ai
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/buzzsearch-ai/plans/buzzsearch-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buzzsearch-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/buzzsearch-ai/llms/buzzsearch-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buzzsearch-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/buzzsearch-ai/well-known/buzzsearch-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buzzsearch-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/buzzsearch-ai/hosts/buzzsearch-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buzzsearch-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/buzzsearch-ai/vendors/buzzsearch-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buzzsearch-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/buzzsearch-ai/packages/buzzsearch-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/buzzsearch-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/buzzsearch-ai/packages/buzzsearch-ai-packages.yml
  title: ''
  type: Packages
  url: packages/buzzsearch-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buzzsearch.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buzzsearch.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://buzzsearch.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://buzzsearch.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buzzsearch
- group: auth
  href: https://artifacts.apis.io/buzzsearch-ai/security/buzzsearch-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buzzsearch-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buzzsearch.ai/
- group: commercial
  href: https://artifacts.apis.io/buzzsearch-ai/terms/buzzsearch-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buzzsearch-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buzzsearch-ai/privacy/buzzsearch-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buzzsearch-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buzzsearch-ai/eligibility/buzzsearch-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buzzsearch-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buzzsearch-ai/ai-preferences/buzzsearch-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buzzsearch-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buzzsearch-ai/data-license/buzzsearch-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buzzsearch-ai-data-license.yml
created: '2026-11-03'
description: BuzzSearch provides AI‑powered tools to discover ad angles on Reddit and TikTok, tracking brand visibility across ChatGPT, Gemini, and Google AI Overviews. It monitors rankings, sentiment, and citations in real time, helping marketers improve their outreach and measure impact across major social platforms.
image: https://og.bonemeal.ai/?title=Ad+angles+from+real+comments&template=buzzsearch
layout: provider
modified: '2026-11-03'
name: BuzzSearch
nav: Providers
network: true
overview: 'BuzzSearch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Artificial Intelligence, Social Media, Analytics, and Advertising.


  BuzzSearch''s developer surface includes pricing, engineering blog, and 17 more developer resources.'
plans:
- name: BuzzSearch Plans Pricing
  plan_count: 4
  slug: buzzsearch-ai-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 22.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.66
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BuzzSearch Domain Security
  slug: buzzsearch-ai-domain-security
  summary_line: TLSv1.3
slug: buzzsearch-ai
tags:
- Marketing
- Artificial Intelligence
- Social Media
- Analytics
- Advertising
website: https://buzzsearch.ai/
---
