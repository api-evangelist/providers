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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Error tracking in Claude Code, Cursor and Codex via Vinktar MCP
  name: Vinktar API
  slug: vinktar-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/vinktar-com/plans/vinktar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vinktar-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/vinktar-com/cli/vinktar-com-cli.yml
  title: ''
  type: CLI
  url: cli/vinktar-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/vinktar-com/llms/vinktar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vinktar-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vinktar-com/well-known/vinktar-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vinktar-com-security.txt
- group: agent
  href: https://artifacts.apis.io/vinktar-com/well-known/vinktar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vinktar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vinktar-com/hosts/vinktar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vinktar-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://vinktar.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/vinktar-com/security/vinktar-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vinktar-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vinktar-com/security/vinktar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinktar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vinktar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vinktar.com/docs/migrate-sentry
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vinktarhq
- group: commercial
  title: ''
  type: Pricing
  url: https://vinktar.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vinktar.com/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://vinktar.com/security
- group: start
  title: ''
  type: SignUp
  url: https://vinktar.com/signup?landing=home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vinktar.com/legal/terms
coverage:
  checked: '2026-11-28'
  detail: Provider documentation is public but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://vinktar.com/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vinktar provides error tracking and monitoring for coding agents, offering a platform where agents can read error data, stack traces, and user interactions. It supports multiple SDKs (browser, Node.js, PHP, Laravel, Symfony) and offers plans ranging from free to enterprise, with data stored in Helsinki, Finland. The service emphasizes privacy, security, and easy integration without requiring code changes for Sentry users.
image: https://vinktar.com/og.png?v=2
layout: provider
modified: '2026-11-27'
name: Vinktar
nav: Providers
network: true
overview: 'Vinktar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Error Tracking, Monitoring, SDK, and Privacy.


  Vinktar''s developer surface includes CLI, getting-started guide, documentation, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Vinktar Plans Pricing
  plan_count: 4
  slug: vinktar-com-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 27.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vinktar Domain Security
  slug: vinktar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vinktar Vulnerability Disclosure
  slug: vinktar-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vinktar-com
tags:
- Company
- Error Tracking
- Monitoring
- SDK
- Privacy
website: https://vinktar.com/
---
