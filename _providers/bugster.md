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
    cli: half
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
  score: 3.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/bugster/plans/bugster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bugster-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://bugster.dev/blog
- group: auth
  href: https://artifacts.apis.io/bugster/security/bugster-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bugster-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://bugster.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bugster.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bugster.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bugster.dev/quickstart
- group: company
  title: ''
  type: Blog
  url: https://newsletter.bugster.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://bugster.dev/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.bugster.dev/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.bugster.dev/auth/sign-in
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/fQtsfDmwNA
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bugster.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bugster.dev/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bugsterapp
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bugster.dev/changelog
- group: agent
  href: https://artifacts.apis.io/bugster/llms/bugster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bugster-llms.txt
- group: build
  href: https://artifacts.apis.io/bugster/packages/bugster-packages.yml
  title: ''
  type: Packages
  url: packages/bugster-packages.yml
- group: build
  href: https://artifacts.apis.io/bugster/packages/bugster-packages.yml
  title: ''
  type: SDKs
  url: packages/bugster-packages.yml
- group: build
  href: https://artifacts.apis.io/bugster/cli/bugster-cli.yml
  title: ''
  type: CLI
  url: cli/bugster-cli.yml
- group: operate
  href: https://artifacts.apis.io/bugster/changelog/bugster-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bugster-changelog.yml
- group: auth
  href: https://artifacts.apis.io/bugster/security/bugster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bugster-domain-security.yml
created: '2026-07-17'
description: Bugster is an AI-powered end-to-end testing and QA automation platform for web applications. It provides an autonomous QA agent that simulates a real user in a real browser, clicking, typing, and navigating to validate critical flows, then reports what is broken directly in your pull request. Developers describe test scenarios in plain English and Bugster generates, runs, and self-heals the test suite, eliminating flaky, hand-maintained scripts. The product is delivered primarily through the Bugster CLI (auth, init, generate, run, update, destructive, and interactive shell commands) plus a web app, GitHub App, and CI/CD integrations for Vercel, Netlify, Railway, and Google Cloud Build. It also ships a destructive testing agent that actively tries to break changed pages to surface bugs before release. Bugster is a portfolio company of 500 Global and targets developers at VC-backed startups who want to ship with confidence.
image: https://www.bugster.dev/images/og/bugster-og.png
layout: provider
modified: '2026-10-06'
name: Bugster
nav: Providers
network: true
overview: 'Bugster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Testing, QA, Test Automation, and End-to-End Testing.


  Bugster''s developer surface includes engineering blog, documentation, getting-started guide, pricing, signup flow, support, changelog, and 15 more developer resources.'
plans:
- name: Bugster Plans Pricing
  plan_count: 2
  slug: bugster-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 27.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.53
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 27.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bugster/bugster-2026-07-25T204040.png
security:
- kind: domain-security
  name: Bugster Domain Security
  slug: bugster-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Bugster Trust Center
  slug: bugster-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: bugster
tags:
- Company
- Testing
- QA
- Test Automation
- End-to-End Testing
- Developer Tools
- CLI
- Artificial Intelligence
- Browser Automation
- CI/CD
website: https://bugster.dev
---
