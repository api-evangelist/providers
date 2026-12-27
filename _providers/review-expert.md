---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    event_surface_described: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/review-expert/rate-limits/review-expert-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/review-expert-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/review-expert/plans/review-expert-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/review-expert-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/review-expert/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/review-expert/llms/review-expert-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/review-expert-llms.txt
- group: agent
  href: https://artifacts.apis.io/review-expert/well-known/review-expert-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/review-expert-well-known.yml
- group: other
  href: https://artifacts.apis.io/review-expert/hosts/review-expert-hosts.yml
  title: ''
  type: Hosts
  url: hosts/review-expert-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://review.expert/integrations/webhooks
- group: start
  title: ''
  type: Login
  url: https://review.expert/login
- group: auth
  href: https://artifacts.apis.io/review-expert/security/review-expert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/review-expert-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://review.expert/
- group: docs
  title: ''
  type: Documentation
  url: https://review.expert/docs/setup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://review.expert/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://review.expert/pricing
- group: company
  title: ''
  type: Blog
  url: https://review.expert/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://review.expert/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://review.expert/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://review.expert/privacy
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are served as JavaScript-rendered shells with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract available.
  evidence:
  - status: 200
    url: https://review.expert/docs/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Review Expert provides a unified platform for managing App Store and Google Play reviews. It syncs reviews via official Apple and Google APIs, routes them to tools like Slack, Linear, Teams, Zendesk, and supports AI‑generated draft replies. Features include sentiment analysis, dashboards, and customizable webhooks, with plans ranging from starter to enterprise. The service offers a 14‑day free trial and integrates with multiple third‑party tools to streamline app review management for teams.
image: https://review.expert/og-video/review-expert.png
layout: provider
modified: '2026-11-23'
name: Review Expert
nav: Providers
network: true
overview: 'Review Expert is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Review Management, App Store, Google Play, and Software-as-a-Service.


  Review Expert''s developer surface includes documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Review Expert Plans Pricing
  plan_count: 3
  slug: review-expert-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Review Expert Rate Limits
  slug: review-expert-rate-limits
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.0
    catalog_earned_first_party: 20.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 55.4
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.7
  provenance:
    mcp: unknown
    skills: unknown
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
security:
- kind: domain-security
  name: Review Expert Domain Security
  slug: review-expert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: review-expert
tags:
- Company
- Review Management
- App Store
- Google Play
- Software-as-a-Service
website: https://review.expert/
---
