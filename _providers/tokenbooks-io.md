---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tokenbooks provides a public API for crypto accounting and treasury operations.
  name: Tokenbooks API
  slug: tokenbooks-api
artifact_total: 2
common:
- group: operate
  title: ''
  type: Support
  url: https://help.tokenbooks.io/en/feature-requests
- group: operate
  href: https://artifacts.apis.io/tokenbooks-io/changelog/tokenbooks-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tokenbooks-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/tokenbooks-io/llms/tokenbooks-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokenbooks-io-llms.txt
- group: other
  href: https://artifacts.apis.io/tokenbooks-io/hosts/tokenbooks-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tokenbooks-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tokenbooks-io/vendors/tokenbooks-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tokenbooks-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tokenbooks.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tokenbooks
- group: auth
  href: https://artifacts.apis.io/tokenbooks-io/security/tokenbooks-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokenbooks-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokenbooks.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tokenbooks.io/use-cases/public-api
- group: docs
  title: ''
  type: APIReference
  url: https://tokenbooks.io/use-cases/public-api
- group: company
  title: ''
  type: Blog
  url: https://tokenbooks.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokenbooks.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokenbooks.io/privacy
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found; only MCP endpoint is available.
  evidence:
  - status: 405
    url: https://api.tokenbooks.io/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tokenbooks provides crypto accounting and treasury software for Web3 teams, enabling finance departments to sync wallets, exchanges, and bank accounts, review accounting‑ready activity, manage payments, and generate close‑ready reports without spreadsheet‑heavy processes. The platform supports multi‑chain accounting, payment approvals, audit trails, and integrates with major wallets, exchanges, and accounting tools to streamline crypto finance operations for businesses.
image: https://tokenbooks.io/og-default.png
layout: provider
modified: '2026-11-26'
name: Tokenbooks
nav: Providers
network: true
overview: 'Tokenbooks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Cryptocurrency, Accounting, Web3, and Treasury.


  Tokenbooks'' developer surface includes support, changelog, documentation, API reference, engineering blog, and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tokenbooks Domain Security
  slug: tokenbooks-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tokenbooks-io
tags:
- Finance
- Cryptocurrency
- Accounting
- Web3
- Treasury
website: https://tokenbooks.io/
---
