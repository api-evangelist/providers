---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
  score: 14.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server that lets an authenticated Spek workspace member work with workspaces, apps, keyword research, listing proposals, drafts and rankings from AI assistants such as Ch
  name: Spek MCP Server
  slug: spek-mcp
- description: App Store and Google Play intelligence API covering app metadata by storefront, keyword rankings, competitor visibility and keyword research signals for dashboards and data pipelines. Access is arrang
  name: Spek Data API
  slug: spek-data-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/spek-app/plans/spek-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spek-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/spek-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/spek-app/cli/spek-app-cli.yml
  title: ''
  type: CLI
  url: cli/spek-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/spek-app/changelog/spek-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spek-app-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://spek.app/security
- group: auth
  href: https://artifacts.apis.io/spek-app/authentication/spek-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spek-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/spek-app/llms/spek-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spek-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/spek-app/well-known/spek-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spek-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/spek-app/hosts/spek-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spek-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/spek-app/vendors/spek-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spek-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://spek.app/security
- group: auth
  href: https://artifacts.apis.io/spek-app/security/spek-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spek-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spek-app/security/spek-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spek-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spek-app/security/spek-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spek-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spek.app
- group: docs
  title: ''
  type: Documentation
  url: https://spek.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://spek.app/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://spek.app/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://spek.app/pricing
- group: start
  title: ''
  type: Login
  url: https://spek.app/login
- group: start
  title: ''
  type: SignUp
  url: https://spek.app/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spek.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spek.app/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://spek.app/press
- group: operate
  title: ''
  type: Contact
  url: https://spek.app/contact
- group: agent
  title: ''
  type: LLMsTxt
  url: https://spek.app/llms.txt
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://spek.app/mcp
  - status: 200
    url: https://spek.app
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Spek is a web-based app store optimization (ASO) workspace for independent developers, growth teams and agencies managing iOS and Android apps, operated by SHARK INTELLIGENCE - FZCO (Dubai). It researches App Store and Google Play keywords and competitors, drafts localized listing proposals for team review, publishes approved updates through connected store accounts and tracks keyword rankings. Spek exposes its workspace to AI assistants through a remote OAuth-protected MCP server, publishes an llms.txt reference, a reference CLI and agent skills, and offers a separate App Store and Google Play data API on request.
image: https://spek.app/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at spek.app requiring OAuth; 249 tools listed.
  name: Spek MCP server
  slug: spek-mcp-server
modified: '2026-12-16'
name: Spek
nav: Providers
network: true
overview: 'Spek is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, App Store Optimization, ASO, Mobile App, and Keyword Research.


  Spek''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Spek Plans Pricing
  plan_count: 2
  slug: spek-app-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 32.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Spek Authentication
  slug: spek-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Spek Domain Security
  slug: spek-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spek Vulnerability Disclosure
  slug: spek-app-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Spek Trust Center
  slug: spek-app-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 3
skills:
- name: keyword-comparison
  slug: spek-app-keyword-comparison
  url: https://artifacts.apis.io/spek-app/skills/spek-app-keyword-comparison.md
- name: listing-review
  slug: spek-app-listing-review
  url: https://artifacts.apis.io/spek-app/skills/spek-app-listing-review.md
- name: localization-brief
  slug: spek-app-localization-brief
  url: https://artifacts.apis.io/spek-app/skills/spek-app-localization-brief.md
slug: spek-app
tags:
- Company
- App Store Optimization
- ASO
- Mobile App
- Keyword Research
- MCP
- App Store
- Google Play
website: https://spek.app
---
