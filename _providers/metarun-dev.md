---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://metarun.dev/guides
- group: commercial
  href: https://artifacts.apis.io/metarun-dev/plans/metarun-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metarun-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/metarun-dev/cli/metarun-dev-cli.yml
  title: ''
  type: CLI
  url: cli/metarun-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/metarun-dev/changelog/metarun-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/metarun-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/metarun-dev/authentication/metarun-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metarun-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/metarun-dev/conformance/metarun-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metarun-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/metarun-dev/llms/metarun-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metarun-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/metarun-dev/well-known/metarun-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metarun-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/metarun-dev/hosts/metarun-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metarun-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/metarun-dev/vendors/metarun-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metarun-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://metarun.dev/security
- group: start
  title: ''
  type: Login
  url: https://metarun.dev/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://metarun.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://metarun.dev/guides/testflight-external-testers
- group: auth
  href: https://artifacts.apis.io/metarun-dev/security/metarun-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/metarun-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/metarun-dev/security/metarun-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metarun-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metarun.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://metarun.dev/pricing
- group: operate
  title: ''
  type: Support
  url: https://metarun.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metarun.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metarun.dev/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://metarun.dev/api/mcp
  - status: 200
    url: https://metarun.dev/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MetaRun is an AI‑agentic platform for managing App Store Connect. It enables Claude, Code, Codex, Cursor, Xcode, ChatGPT and its own MILO operator to ship releases, localize listings, price 175 storefronts, and respond to reviews. The service runs on a hosted MCP server with a CLI and a ChatGPT app, and all changes are approved by a human before reaching Apple.
image: https://metarun.dev/opengraph-image
layout: provider
modified: '2026-11-18'
name: MetaRun
nav: Providers
network: true
overview: 'MetaRun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include App Store Connect, AI Agents, Pricing, and Localization.


  MetaRun''s developer surface includes documentation, CLI, changelog, authentication, getting-started guide, pricing, support, and 14 more developer resources.'
plans:
- name: MetaRun Plans Pricing
  plan_count: 4
  slug: metarun-dev-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 31.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.09
  coverage:
    artifact_dirs: 13
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 46.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metarun-dev/metarun-dev-2026-12-08T230923.png
security:
- kind: authentication
  name: MetaRun Authentication
  slug: metarun-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MetaRun Domain Security
  slug: metarun-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MetaRun Vulnerability Disclosure
  slug: metarun-dev-vulnerability-disclosure
  summary_line: no policy recorded
slug: metarun-dev
tags:
- App Store Connect
- AI Agents
- Pricing
- Localization
website: https://metarun.dev/
---
