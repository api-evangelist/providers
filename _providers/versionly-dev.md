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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versionly provides an API tooling platform for monitoring and fixing third‑party APIs.
  name: Versionly API
  slug: versionly-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/versionly-dev/llms/versionly-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/versionly-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/versionly-dev/well-known/versionly-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/versionly-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/versionly-dev/hosts/versionly-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/versionly-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/versionly-dev/packages/versionly-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/versionly-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/versionly-dev/packages/versionly-dev-packages.yml
  title: ''
  type: Packages
  url: packages/versionly-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://versionly.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://versionly.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://app.versionly.dev/login
- group: docs
  title: ''
  type: APIReference
  url: https://versionly.dev/docs
- group: auth
  href: https://artifacts.apis.io/versionly-dev/security/versionly-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/versionly-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://versionly.dev/
coverage:
  checked: '2026-11-28'
  detail: Docs page https://versionly.dev/docs is a JavaScript‑rendered SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://versionly.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: WoWSQL Technologies Private Limited, operating as Versionly, provides self‑maintaining API tooling that automatically detects breaking changes in third‑party APIs like Stripe, OpenAI, and Twilio, generates patch code, and opens pull requests to keep client applications up‑to‑date. The platform offers an SDK, MCP integration for AI assistants, and hosted services for developers to monitor and fix API dependencies.
image: https://versionly.dev/opengraph-image
layout: provider
modified: '2026-11-27'
name: WoWSQL Technologies Private Limited
nav: Providers
network: true
overview: 'WoWSQL Technologies Private Limited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Developer Tools, Monitoring, and Self Maintaining.


  WoWSQL Technologies Private Limited''s developer surface includes API reference and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WoWSQL Technologies Private Limited Domain Security
  slug: versionly-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: versionly-dev
tags:
- Automation
- Developer Tools
- Monitoring
- Self Maintaining
website: https://versionly.dev/
---
