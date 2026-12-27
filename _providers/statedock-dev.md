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
- description: StateDock provides an API platform, but no public machine‑readable contract was found.
  name: StateDock API
  slug: statedock-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/statedock-dev/changelog/statedock-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/statedock-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/statedock-dev/authentication/statedock-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statedock-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/statedock-dev/well-known/statedock-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statedock-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/statedock-dev/hosts/statedock-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statedock-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/statedock-dev/vendors/statedock-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statedock-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statedock.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statedock.dev/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/statedock/statedock/tree/main/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://statedock.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://statedock.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://statedock.dev/agent
- group: auth
  href: https://artifacts.apis.io/statedock-dev/security/statedock-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statedock-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statedock.dev/
coverage:
  checked: '2026-11-26'
  detail: Provider's docs are public HTML but no OpenAPI, AsyncAPI, GraphQL, or gRPC spec could be retrieved.
  evidence:
  - status: 0
    url: https://api.statedock.dev/openapi.json
  - status: 200
    url: https://statedock.dev/doc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: StateDock offers shared project memory that records goals, decisions, and handoffs for coding agents. It can be self‑hosted under an AGPL‑3.0 license or used as a SaaS service, allowing individual developers or small teams to connect agents via OAuth and manage tasks across tools, devices, and people.
image: https://statedock.dev/og-card.png
layout: provider
modified: '2026-11-25'
name: StateDock
nav: Providers
network: true
overview: 'StateDock is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Project Memory, Self‑hosted SaaS, Open Source, MCP, and OAuth.


  StateDock''s developer surface includes changelog, authentication, documentation, engineering blog, getting-started guide, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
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
- kind: authentication
  name: StateDock Authentication
  slug: statedock-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StateDock Domain Security
  slug: statedock-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: statedock-dev
tags:
- Project Memory
- Self‑hosted SaaS
- Open Source
- MCP
- OAuth
website: https://statedock.dev/
---
