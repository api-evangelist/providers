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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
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
  score: 2.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Flowsery, the AI session replay that finds bugs on autopilot.
  name: Flowsery Public API
  slug: flowsery-public-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/flowsery-com/plans/flowsery-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowsery-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/flowsery-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flowsery-com/conformance/flowsery-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowsery-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowsery-com/llms/flowsery-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowsery-com-llms.txt
- group: other
  href: https://artifacts.apis.io/flowsery-com/hosts/flowsery-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowsery-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowsery-com/vendors/flowsery-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowsery-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowsery.com/terms
- group: operate
  title: ''
  type: Support
  url: https://flowsery.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowsery.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://flowsery.com/pricing
- group: start
  title: ''
  type: Login
  url: https://flowsery.com/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TarasShyn
- group: docs
  title: ''
  type: Documentation
  url: https://flowsery.com/docs
- group: company
  title: ''
  type: Blog
  url: https://flowsery.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://flowsery.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://flowsery.com/changelog
- group: auth
  href: https://artifacts.apis.io/flowsery-com/security/flowsery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowsery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowsery.com/
created: '2026-11-08'
description: Flowsery provides privacy‑first product analytics, AI‑powered session replay, and revenue attribution. It records every user session without cookies or personal data, then uses artificial intelligence to surface bugs, drop‑offs, and revenue insights. The platform offers self‑serve plans with team pricing, multilingual support, and a hosted MCP server for integration with AI agents. Flowsery aims to help product teams understand user behavior while respecting privacy.
image: https://flowsery.com/opengraph-image.png
layout: provider
modified: '2026-11-08'
name: Flowsery
nav: Providers
network: true
overview: 'Flowsery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Artificial Intelligence, Privacy, Product, and Session Replay.


  Flowsery''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, API reference, and 12 more developer resources.'
plans:
- name: Flowsery Plans Pricing
  plan_count: 2
  slug: flowsery-com-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 29.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowsery-com/flowsery-com-2026-12-08T210105.png
security:
- kind: domain-security
  name: Flowsery Domain Security
  slug: flowsery-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flowsery-com
tags:
- Analytics
- Artificial Intelligence
- Privacy
- Product
- Session Replay
website: https://flowsery.com/
---
