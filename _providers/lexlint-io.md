---
access_model:
  confidence: medium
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LexLint provides automated compliance linting via its API.
  name: LexLint API
  slug: lexlint-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/lexlint-io/plans/lexlint-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lexlint-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lexlint-io/authentication/lexlint-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lexlint-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/lexlint-io/llms/lexlint-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexlint-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lexlint-io/mcp/lexlint-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lexlint-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lexlint-io/well-known/lexlint-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexlint-io-security.txt
- group: auth
  href: https://artifacts.apis.io/lexlint-io/well-known/lexlint-io-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexlint-io-my-security.txt
- group: auth
  href: https://artifacts.apis.io/lexlint-io/well-known/lexlint-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexlint-io-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/lexlint-io/well-known/lexlint-io-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexlint-io-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/lexlint-io/well-known/lexlint-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexlint-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexlint-io/hosts/lexlint-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexlint-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lexlint-io/vendors/lexlint-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lexlint-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/lexlint-io/packages/lexlint-io-packages.yml
  title: ''
  type: SDKs
  url: packages/lexlint-io-packages.yml
- group: build
  href: https://artifacts.apis.io/lexlint-io/packages/lexlint-io-packages.yml
  title: ''
  type: Packages
  url: packages/lexlint-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://lexlint.io/law/section/security
- group: start
  title: ''
  type: Sandbox
  url: https://mcp.lexlint.io/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lexlint.io/law/section/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lexlint.io/plans
- group: company
  title: ''
  type: Newsroom
  url: https://lexlint.io/news
- group: start
  title: ''
  type: Login
  url: https://my.lexlint.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.lexlint.io/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.lexlint.io/reference/endpoint
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lexlint.io/
- group: auth
  href: https://artifacts.apis.io/lexlint-io/security/lexlint-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lexlint-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lexlint-io/security/lexlint-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexlint-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lexlint.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://lexlint.io/about
created: '2026-11-15'
description: LexLint provides automated compliance linting for applications, checking against a wide range of laws including AI, scraping, privacy, cybersecurity, communications, content moderation, product liability, digital accessibility, digital identity, cloud services, export control, age‑gating, and reuse law. It offers developers clear, citation‑backed findings without legal review, helping them understand legal obligations across jurisdictions.
image: https://lexlint.io/static/lexlint/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lexlint.io requiring OAuth.
  name: LexLint MCP Server
  slug: lexlint-io-mcp-yml
modified: '2026-11-15'
name: LexLint
nav: Providers
network: true
overview: 'LexLint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Artificial Intelligence, Privacy, and Cybersecurity.


  LexLint''s developer surface includes authentication, sandbox, pricing, changelog, API reference, documentation, getting-started guide, and 19 more developer resources.'
plans:
- name: LexLint Plans Pricing
  plan_count: 4
  slug: lexlint-io-plans-pricing
random_paper: 29
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 15.1
      score: 22.1
      weight: 0.15
    base: 33.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.15
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 86.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexlint-io/lexlint-io-2026-12-08T224521.png
security:
- kind: authentication
  name: LexLint Authentication
  slug: lexlint-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LexLint Domain Security
  slug: lexlint-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LexLint Vulnerability Disclosure
  slug: lexlint-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lexlint-io
tags:
- Company
- Compliance
- Artificial Intelligence
- Privacy
- Cybersecurity
website: https://lexlint.io/
---
