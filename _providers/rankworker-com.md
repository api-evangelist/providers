---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RankWorker provides a REST API for its SEO platform, but no machine‑readable contract was found.
  name: RankWorker API
  slug: rankworker-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rankworker-com/plans/rankworker-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankworker-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rankworker-com/llms/rankworker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankworker-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rankworker-com/hosts/rankworker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankworker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankworker-com/vendors/rankworker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankworker-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://rankworker.com/integrations/webhooks
- group: start
  title: ''
  type: Login
  url: https://rankworker.com/app/login
- group: company
  title: ''
  type: Blog
  url: https://rankworker.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RankWorker
- group: auth
  href: https://artifacts.apis.io/rankworker-com/security/rankworker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankworker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankworker.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://rankworker.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rankworker.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rankworker.com/privacy-policy
coverage:
  checked: '2026-11-23'
  detail: The provider's website and API host return 404 for common OpenAPI spec URLs, and no documentation host is identified.
  evidence:
  - status: 404
    url: https://api.rankworker.com/openapi.json
  - status: 404
    url: https://api.rankworker.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RankWorker provides an AI‑powered SEO platform that generates keyword research, content plans, and fully written articles with custom images. Users can automate publishing to Shopify, WordPress, and Next.js, and access a REST API, webhooks, and IndexNow integration. The service offers a subscription model with a 30‑article‑per‑month plan, a free 3‑day trial, and transparent pricing. It also includes an MCP server for AI agents and supports multiple languages and human support via Discord.
image: https://rankworker.com/assets/img/rankworker-og.jpg
layout: provider
modified: '2026-11-22'
name: RankWorker
nav: Providers
network: true
overview: 'RankWorker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Content Generation, Software-as-a-Service, and Marketing.


  RankWorker''s developer surface includes engineering blog, pricing, and 11 more developer resources.'
plans:
- name: RankWorker Plans Pricing
  plan_count: 1
  slug: rankworker-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 19.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RankWorker Domain Security
  slug: rankworker-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rankworker-com
tags:
- SEO
- Artificial Intelligence
- Content Generation
- Software-as-a-Service
- Marketing
website: https://rankworker.com/
---
