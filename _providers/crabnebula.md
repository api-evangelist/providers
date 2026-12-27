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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Release distribution and auto-update service for Tauri and cargo-packager apps. Releases are managed with the cn CLI (API key auth); apps poll the documented CDN update endpoint https://cdn.crabnebula
  name: CrabNebula Cloud
  slug: crabnebula-cloud
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/crabnebula/rate-limits/crabnebula-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crabnebula-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crabnebula/plans/crabnebula-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crabnebula-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/crabnebula/cli/crabnebula-cli.yml
  title: ''
  type: CLI
  url: cli/crabnebula-cli.yml
- group: operate
  href: https://artifacts.apis.io/crabnebula/changelog/crabnebula-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crabnebula-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://crabnebula.dev/vulnerability-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/crabnebula/authentication/crabnebula-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crabnebula-authentication.yml
- group: agent
  href: https://artifacts.apis.io/crabnebula/llms/crabnebula-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crabnebula-llms.txt
- group: auth
  href: https://artifacts.apis.io/crabnebula/well-known/crabnebula-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crabnebula-security.txt
- group: agent
  href: https://artifacts.apis.io/crabnebula/well-known/crabnebula-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crabnebula-well-known.yml
- group: other
  href: https://artifacts.apis.io/crabnebula/hosts/crabnebula-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crabnebula-hosts.yml
- group: other
  href: https://artifacts.apis.io/crabnebula/vendors/crabnebula-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crabnebula-vendors.yml
- group: build
  href: https://artifacts.apis.io/crabnebula/packages/crabnebula-packages.yml
  title: ''
  type: SDKs
  url: packages/crabnebula-packages.yml
- group: build
  href: https://artifacts.apis.io/crabnebula/packages/crabnebula-packages.yml
  title: ''
  type: Packages
  url: packages/crabnebula-packages.yml
- group: auth
  href: https://artifacts.apis.io/crabnebula/security/crabnebula-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crabnebula-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crabnebula/security/crabnebula-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crabnebula-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crabnebula.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crabnebula.dev
- group: company
  title: ''
  type: Blog
  url: https://crabnebula.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crabnebula-dev
- group: company
  title: ''
  type: Newsroom
  url: https://crabnebula.dev/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crabnebula.dev/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://crabnebula.dev/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crabnebula.dev/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.crabnebula.dev/cloud/org-management/billing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.crabnebula.dev/cloud/changelogs
coverage:
  checked: '2026-11-24'
  detail: CrabNebula Cloud is driven by the cn CLI with API keys and a documented CDN update URL template, but docs.crabnebula.dev publishes no REST reference or OpenAPI and api.crabnebula.dev serves no contract.
  evidence:
  - status: 200
    url: https://docs.crabnebula.dev/llms.txt
  - status: 200
    url: https://docs.crabnebula.dev/cloud/cli/install
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: 'CrabNebula is the company co-founded by Tauri maintainers that builds tooling for Tauri desktop and mobile apps: CrabNebula Cloud (release distribution, CDN downloads and auto-update endpoints driven by the cn CLI with API keys), DevTools for Tauri, the cargo-packager / @crabnebula/packager bundler and updater, Tauri plugins, MCPurify for sanitizing MCP requests, and EU Cyber Resilience Act compliance services.'
image: https://crabnebula.dev/img/social-preview.jpg
layout: provider
modified: '2026-11-24'
name: CrabNebula
nav: Providers
network: true
overview: 'CrabNebula is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tauri, Desktop Applications, Software Distribution, and Auto Updates.


  CrabNebula''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, support, pricing, and 18 more developer resources.'
plans:
- name: CrabNebula Plans Pricing
  plan_count: 1
  slug: crabnebula-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: CrabNebula Rate Limits
  slug: crabnebula-rate-limits
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 32.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.8
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 85.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CrabNebula Authentication
  slug: crabnebula-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CrabNebula Domain Security
  slug: crabnebula-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CrabNebula Vulnerability Disclosure
  slug: crabnebula-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: crabnebula
tags:
- Company
- Tauri
- Desktop Applications
- Software Distribution
- Auto Updates
- Developer Tools
- Rust
website: https://crabnebula.dev/
---
