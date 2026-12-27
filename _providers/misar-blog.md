---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Misar.Blog developer platform providing endpoints for chat, completions, search and other AI-powered features.
  name: Misar.Dev API
  slug: misardev-api
artifact_total: 6
asyncapis:
- description: ''
  name: Misar Blog Webhooks
  slug: misar-blog-webhooks
common:
- group: auth
  title: ''
  type: Security
  url: https://www.misar.blog/security
- group: auth
  href: https://artifacts.apis.io/misar-blog/well-known/misar-blog-misar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/misar-blog-misar-security.txt
- group: commercial
  href: https://artifacts.apis.io/misar-blog/plans/misar-blog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/misar-blog-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/misar-blog/asyncapi/misar-blog-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/misar-blog-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/misar-blog/changelog/misar-blog-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/misar-blog-changelog.yml
- group: start
  href: https://artifacts.apis.io/misar-blog/sandbox/misar-blog-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/misar-blog-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/misar-blog/authentication/misar-blog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/misar-blog-authentication.yml
- group: agent
  href: https://artifacts.apis.io/misar-blog/llms/misar-blog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/misar-blog-llms.txt
- group: other
  href: https://artifacts.apis.io/misar-blog/a2a/misar-blog-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/misar-blog-a2a.yml
- group: auth
  href: https://artifacts.apis.io/misar-blog/well-known/misar-blog-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/misar-blog-www-security.txt
- group: auth
  href: https://artifacts.apis.io/misar-blog/well-known/misar-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/misar-blog-security.txt
- group: auth
  href: https://artifacts.apis.io/misar-blog/well-known/misar-blog-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/misar-blog-api-security.txt
- group: agent
  href: https://artifacts.apis.io/misar-blog/well-known/misar-blog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/misar-blog-well-known.yml
- group: other
  href: https://artifacts.apis.io/misar-blog/hosts/misar-blog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/misar-blog-hosts.yml
- group: other
  href: https://artifacts.apis.io/misar-blog/vendors/misar-blog-vendors.yml
  title: ''
  type: Vendors
  url: vendors/misar-blog-vendors.yml
- group: build
  href: https://artifacts.apis.io/misar-blog/packages/misar-blog-packages.yml
  title: ''
  type: SDKs
  url: packages/misar-blog-packages.yml
- group: build
  href: https://artifacts.apis.io/misar-blog/packages/misar-blog-packages.yml
  title: ''
  type: Packages
  url: packages/misar-blog-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.misar.io/dev/getting-started/index
- group: docs
  title: ''
  type: Documentation
  url: https://docs.misar.blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.misar.io/blog
- group: auth
  href: https://artifacts.apis.io/misar-blog/security/misar-blog-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/misar-blog-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/misar-blog/security/misar-blog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/misar-blog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://misar.blog/
coverage:
  checked: '2026-11-18'
  detail: Provider's documentation is served as HTML pages without a machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 502
    url: https://api.misar.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Misar.Blog is a free blogging platform that offers custom domains, AI-powered citation tracking, and API integrations. It provides writers with tools for AI-driven content discovery, monetization options, and full control over their brand. The service includes a 7‑day free trial, high creator earnings, and features like AI writing assistance and analytics.
layout: provider
modified: '2026-11-18'
name: Misar.Blog
nav: Providers
network: true
overview: 'Misar.Blog is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blogging, Artificial Intelligence, Content Creation, Platform, and Free.


  The Misar.Blog catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Misar.Blog''s developer surface includes changelog, sandbox, authentication, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Misar.Blog Plans Pricing
  plan_count: 10
  slug: misar-blog-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 36.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 80.4
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Misar.Blog Authentication
  slug: misar-blog-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Misar.Blog Domain Security
  slug: misar-blog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Misar.Blog Vulnerability Disclosure
  slug: misar-blog-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: misar-blog
tags:
- Blogging
- Artificial Intelligence
- Content Creation
- Platform
- Free
website: https://misar.blog/
---
