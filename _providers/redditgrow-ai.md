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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RedditGrow provides marketing guides and API documentation for integrating Reddit lead generation.
  name: RedditGrow API
  slug: redditgrow-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/redditgrow-ai/plans/redditgrow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redditgrow-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/redditgrow-ai/llms/redditgrow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redditgrow-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/redditgrow-ai/well-known/redditgrow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redditgrow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/redditgrow-ai/hosts/redditgrow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redditgrow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/redditgrow-ai/vendors/redditgrow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redditgrow-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redditgrow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redditgrow.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://redditgrow.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://redditgrow.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://redditgrow.ai/blog
- group: auth
  href: https://artifacts.apis.io/redditgrow-ai/security/redditgrow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redditgrow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redditgrow.ai/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI or gRPC specs were found.
  evidence:
  - status: 200
    url: https://redditgrow.ai/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RedditGrow provides an AI‑powered platform that scans Reddit posts to identify buying‑intent conversations, then helps founders and marketers automatically engage with tailored replies. The service offers lead generation, CRM integration, warm‑up roadmaps, shadow‑ban detection, and analytics, targeting SaaS, agencies, and e‑commerce businesses. It promises a 14‑day money‑back guarantee, subscription plans starting at $79, and claims usage by over 100 founders.
image: https://redditgrow.ai/og-image.png
layout: provider
modified: '2026-11-22'
name: RedditGrow
nav: Providers
network: true
overview: 'RedditGrow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Automation, Brand Monitoring, and Developer Tools.


  RedditGrow''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: RedditGrow Plans Pricing
  plan_count: 1
  slug: redditgrow-ai-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RedditGrow Domain Security
  slug: redditgrow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redditgrow-ai
tags:
- AI Automation
- Brand Monitoring
- Developer Tools
website: https://redditgrow.ai/
---
