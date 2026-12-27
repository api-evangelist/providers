---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/alex/rate-limits/alex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alex/plans/alex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alex/changelog/alex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alex-changelog.yml
- group: operate
  href: https://artifacts.apis.io/alex/lifecycle/alex-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/alex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alex/lifecycle/alex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alex-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/alex/hosts/alex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alex-hosts.yml
- group: build
  href: https://artifacts.apis.io/alex/integrations/alex-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alex-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alex/vendors/alex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alex-vendors.yml
- group: build
  href: https://artifacts.apis.io/alex/packages/alex-packages.yml
  title: ''
  type: SDKs
  url: packages/alex-packages.yml
- group: build
  href: https://artifacts.apis.io/alex/packages/alex-packages.yml
  title: ''
  type: Packages
  url: packages/alex-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.alexcodes.app/
- group: auth
  href: https://artifacts.apis.io/alex/security/alex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alex-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.alexcodes.app/docs/get-started/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.alexcodes.app/docs/get-started/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.alexcodes.app/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.alexcodes.app/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alexcodes.app/pricing
- group: start
  title: ''
  type: Login
  url: https://www.alexcodes.app/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alexcodes.app/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alexcodes.app/privacy.html
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/fwbmYA3fEH
- group: other
  title: ''
  type: X
  url: https://x.com/alexcodes_ai
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/DanielEdrisian/AlexSideBar-Public
created: '2026-12-09'
description: Alex (Alex Inc., alexcodes.app) is a Y Combinator-backed AI coding assistant for Xcode, built for iOS and Swift developers. The macOS app offers AI autofix for Swift and Xcode errors, Tab autocomplete, inline code replacement, chat over selected Xcode code, automatic Swift Package Manager additions, image-to-SwiftUI/UIKit code generation, and support for local models via Ollama and LM Studio. The company announced its team joined OpenAI (Codex); new subscriptions are closed, downloads stopped on October 1, and the app and existing subscriptions shut down on December 31, 2026. It publishes no public API.
image: https://www.alexcodes.app/images/logo.png
layout: provider
modified: '2026-12-09'
name: Alex
nav: Providers
network: true
overview: 'Alex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Coding Assistant, Xcode, Swift, and iOS Development.


  Alex''s developer surface includes changelog, documentation, getting-started guide, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Alex Plans Pricing
  plan_count: 4
  slug: alex-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Alex Rate Limits
  slug: alex-rate-limits
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 30.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 47.0
    catalog_earned_first_party: 20.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alex Domain Security
  slug: alex-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alex
tags:
- Company
- AI Coding Assistant
- Xcode
- Swift
- iOS Development
- Developer Tools
- Artificial Intelligence
- macOS
website: https://www.alexcodes.app/
---
