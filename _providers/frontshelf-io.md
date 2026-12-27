---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Frontshelf provides a REST API for website audit capabilities.
  name: Frontshelf API
  slug: frontshelf-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/frontshelf-io/cli/frontshelf-io-cli.yml
  title: ''
  type: CLI
  url: cli/frontshelf-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/frontshelf-io/authentication/frontshelf-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frontshelf-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/frontshelf-io/conformance/frontshelf-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontshelf-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frontshelf-io/llms/frontshelf-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontshelf-io-llms.txt
- group: other
  href: https://artifacts.apis.io/frontshelf-io/hosts/frontshelf-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontshelf-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontshelf-io/vendors/frontshelf-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontshelf-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/frontshelf-io/packages/frontshelf-io-packages.yml
  title: ''
  type: SDKs
  url: packages/frontshelf-io-packages.yml
- group: build
  href: https://artifacts.apis.io/frontshelf-io/packages/frontshelf-io-packages.yml
  title: ''
  type: Packages
  url: packages/frontshelf-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frontshelf.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frontshelf.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://frontshelf.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://frontshelf.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://frontshelf.io/docs/api
- group: auth
  href: https://artifacts.apis.io/frontshelf-io/security/frontshelf-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontshelf-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frontshelf.io/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://frontshelf.io/mcp
  - status: 200
    url: https://frontshelf.io/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: Frontshelf provides technical SEO analysis for live websites, scanning up to 100,000 pages and running 346 checks such as broken links, redirect chains, duplicate content, and missing tags. It sends identified problems to a coding agent (e.g., Claude Code, Codex, Cursor, Gemini) which can apply fixes via pull requests, and Frontshelf re‑checks the live pages to confirm the issues are resolved. The service stores each crawl history, shows scores over time, and can connect read‑only to Google Search Console and Analytics for additional metrics.
image: https://frontshelf.io/landing/og.png
layout: provider
modified: '2026-11-08'
name: Frontshelf
nav: Providers
network: true
overview: 'Frontshelf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Technical SEO.


  Frontshelf''s developer surface includes CLI, authentication, engineering blog, getting-started guide, API reference, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 15.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frontshelf-io/frontshelf-io-2026-12-08T210926.png
security:
- kind: authentication
  name: Frontshelf Authentication
  slug: frontshelf-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Frontshelf Domain Security
  slug: frontshelf-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: frontshelf-io
tags:
- Technical SEO
website: https://frontshelf.io/
---
