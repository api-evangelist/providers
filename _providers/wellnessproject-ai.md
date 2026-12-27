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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/wellnessproject-ai/plans/wellnessproject-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wellnessproject-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wellnessproject-ai/changelog/wellnessproject-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wellnessproject-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://wellnessproject.ai/security
- group: agent
  href: https://artifacts.apis.io/wellnessproject-ai/llms/wellnessproject-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wellnessproject-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/wellnessproject-ai/well-known/wellnessproject-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wellnessproject-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/wellnessproject-ai/well-known/wellnessproject-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wellnessproject-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wellnessproject-ai/hosts/wellnessproject-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wellnessproject-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/wellnessproject-ai/vendors/wellnessproject-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wellnessproject-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellnessproject.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://wellnessproject.ai/support
- group: auth
  title: ''
  type: Security
  url: https://wellnessproject.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellnessproject.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://wellnessproject.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://wellnessproject.ai/press
- group: docs
  title: ''
  type: Documentation
  url: https://wellnessproject.ai/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://wellnessproject.ai/whats-new
- group: company
  title: ''
  type: Blog
  url: https://wellnessproject.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://wellnessproject.ai/features/widgets
- group: auth
  href: https://artifacts.apis.io/wellnessproject-ai/security/wellnessproject-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wellnessproject-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wellnessproject-ai/security/wellnessproject-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wellnessproject-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wellnessproject-ai/security/wellnessproject-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellnessproject-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellnessproject.ai/
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are public but no OpenAPI/GraphQL spec is accessible without authentication.
  evidence:
  - status: 200
    url: https://wellnessproject.ai/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Wellness Project is an AI‑powered health tracking platform that offers eight specialist coaching assistants. It syncs data from wearables such as Garmin, COROS, Apple Health, Fitbit, Oura, WHOOP and Health Connect, providing personalized fitness, nutrition and wellness recommendations. Users can start with a free basic plan and upgrade to a Pro subscription for $9.99 per month for advanced insights and coaching.
image: https://wellnessproject.ai/og/social-en.png
layout: provider
modified: '2026-11-28'
name: Wellness Project
nav: Providers
network: true
overview: 'Wellness Project is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Artificial Intelligence, Wearables, Fitness, and Nutrition.


  Wellness Project''s developer surface includes changelog, support, pricing, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: Wellness Project Plans Pricing
  plan_count: 2
  slug: wellnessproject-ai-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 12.1
      score: 24.4
      weight: 0.15
    base: 26.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wellness Project Domain Security
  slug: wellnessproject-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wellness Project Vulnerability Disclosure
  slug: wellnessproject-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Wellness Project Trust Center
  slug: wellnessproject-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: wellnessproject-ai
tags:
- Health
- Artificial Intelligence
- Wearables
- Fitness
- Nutrition
website: https://wellnessproject.ai/
---
