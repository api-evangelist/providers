---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
api_count: 1
apis:
- description: Sprintra provides a persistent memory layer for AI coding agents via its MCP API. Documentation is at https://sprintra.io/docs. No machine‑readable OpenAPI spec was found.
  name: Sprintra API
  slug: sprintra-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sprintra-io/plans/sprintra-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sprintra-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/sprintra-io/cli/sprintra-io-cli.yml
  title: ''
  type: CLI
  url: cli/sprintra-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/sprintra-io/changelog/sprintra-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sprintra-io-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sprintra.io/security
- group: auth
  href: https://artifacts.apis.io/sprintra-io/authentication/sprintra-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sprintra-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/sprintra-io/conformance/sprintra-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sprintra-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sprintra-io/llms/sprintra-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sprintra-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/sprintra-io/well-known/sprintra-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sprintra-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sprintra-io/hosts/sprintra-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sprintra-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sprintra-io/vendors/sprintra-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sprintra-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/sprintra-io/packages/sprintra-io-packages.yml
  title: ''
  type: SDKs
  url: packages/sprintra-io-packages.yml
- group: build
  href: https://artifacts.apis.io/sprintra-io/packages/sprintra-io-packages.yml
  title: ''
  type: Packages
  url: packages/sprintra-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://sprintra.io/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://sprintra.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://sprintra.io/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sprintra.io</code
- group: auth
  href: https://artifacts.apis.io/sprintra-io/security/sprintra-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sprintra-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sprintra-io/security/sprintra-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprintra-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprintra.io/
- group: docs
  title: ''
  type: Documentation
  url: https://sprintra.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sprintra.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://sprintra.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sprintra.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprintra.io/privacy
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript and no OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://sprintra.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Sprintra provides a persistent memory layer for AI coding agents, enabling them to retain context across sessions. It offers a project brain that stores decisions, sprints, and a full workspace, allowing tools like Claude Code, Cursor, Codex, Antigravity, and Gemini CLI to read and write shared memory via MCP. Sprintra supports both SaaS and self‑hosted deployments, with features such as dashboard views, RBAC, and integration of 20+ AI tools, aiming to improve AI‑assisted software development workflows.
image: https://sprintra.io/opengraph-image?180f6018ce87f55c
layout: provider
modified: '2026-11-25'
name: Sprintra
nav: Providers
network: true
overview: 'Sprintra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Development, Software-as-a-Service, and Open Source.


  Sprintra''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Sprintra Plans Pricing
  plan_count: 4
  slug: sprintra-io-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 35.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.55
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sprintra Authentication
  slug: sprintra-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sprintra Domain Security
  slug: sprintra-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sprintra Trust Center
  slug: sprintra-io-trust-center
  summary_line: SOC 2, GDPR
slug: sprintra-io
tags:
- Artificial Intelligence
- Memory
- Development
- Software-as-a-Service
- Open Source
website: https://sprintra.io/
---
