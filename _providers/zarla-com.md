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
    agent_skills: documented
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
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Zarla provides an AI‑powered website builder platform; public documentation is at https://www.zarla.com/guides
  name: Zarla API
  slug: zarla-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/zarla-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/zarla-com/plans/zarla-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zarla-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zarla-com/changelog/zarla-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zarla-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/zarla-com/llms/zarla-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zarla-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/zarla-com/well-known/zarla-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zarla-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/zarla-com/well-known/zarla-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zarla-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zarla-com/hosts/zarla-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zarla-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zarla-com/vendors/zarla-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zarla-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zarla.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.zarla.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zarla.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zarla.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.zarla.com/press
- group: start
  title: ''
  type: Login
  url: https://app.zarla.com/website/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zarlahq
- group: docs
  title: ''
  type: Documentation
  url: https://www.zarla.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.zarla.com/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zarla.com/guides/it-onboarding-checklist
- group: auth
  href: https://artifacts.apis.io/zarla-com/security/zarla-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zarla-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zarla.com/
created: '2026-11-29'
description: Zarla is an AI-powered website builder founded in 2019 that helps small businesses create fully functional, SEO‑optimized sites in seconds. Leveraging Claude and OpenAI models, the platform generates copy, designs, and integrates with Google Business and Stripe for payments. It offers templates across dozens of trades, free building tools, and premium features like lead management and AI visibility checks. Zarla emphasizes privacy, runs on Google Cloud and Vercel, and has earned high ratings on Trustpilot and Google.
image: https://www.zarla.com/og/website-builder.png
layout: provider
modified: '2026-11-29'
name: Zarla
nav: Providers
network: true
overview: 'Zarla is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, Small Business, No-Code, and SEO.


  Zarla''s developer surface includes changelog, support, pricing, documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: Zarla Plans Pricing
  plan_count: 3
  slug: zarla-com-plans-pricing
random_paper: 22
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 30.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zarla Domain Security
  slug: zarla-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zarla-com
tags:
- Artificial Intelligence
- Website Builder
- Small Business
- No-Code
- SEO
website: https://zarla.com/
---
