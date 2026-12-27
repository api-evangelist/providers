---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'KanbanThing API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: KanbanThing API
  slug: kanbanthing-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/kanbanthing-com/rules/kanbanthing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kanbanthing-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kanbanthing-com/vocabulary/kanbanthing-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kanbanthing-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/kanbanthing-com/cli/kanbanthing-com-cli.yml
  title: ''
  type: CLI
  url: cli/kanbanthing-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/kanbanthing-com/authentication/kanbanthing-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kanbanthing-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/kanbanthing-com/conformance/kanbanthing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kanbanthing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kanbanthing-com/llms/kanbanthing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kanbanthing-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kanbanthing-com/hosts/kanbanthing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kanbanthing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kanbanthing-com/vendors/kanbanthing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kanbanthing-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/kanbanthing-com/packages/kanbanthing-com-packages.yml
  title: ''
  type: SDKs
  url: packages/kanbanthing-com-packages.yml
- group: build
  href: https://artifacts.apis.io/kanbanthing-com/packages/kanbanthing-com-packages.yml
  title: ''
  type: Packages
  url: packages/kanbanthing-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/kanbanthing-com/security/kanbanthing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanbanthing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kanbanthing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kanbanthing.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kanbanthing.com/onboarding
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kanbanthing.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kanbanthing.com/privacy
coverage:
  checked: '2026-11-13'
  detail: The provider's documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 525
    url: https://api.kanbanthing.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: KanbanThing provides a free online Kanban board that requires no sign‑up, login, or email. Users create a board, set a password, and share a link for collaborators to view or edit in real time. The service offers multiple themes, a calendar and timeline view, export to JSON or CSV, and a command‑line client. Boards are automatically deleted after 60 days, emphasizing a lightweight, privacy‑focused tool for quick task tracking and AI agent integration.
image: https://www.kanbanthing.com/opengraph-image
layout: provider
modified: '2026-11-13'
name: KanbanThing
nav: Providers
network: true
overview: 'KanbanThing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Kanban, Productivity, Collaboration, No Sign Up, and AI Integration.


  The KanbanThing catalog on APIs.io includes 1 Spectral governance ruleset.


  KanbanThing''s developer surface includes CLI, authentication, documentation, getting-started guide, and 12 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: KanbanThing API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: kanbanthing-com-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.91
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kanbanthing-com/kanbanthing-com-2026-12-08T222410.png
security:
- kind: authentication
  name: KanbanThing Authentication
  slug: kanbanthing-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: KanbanThing Domain Security
  slug: kanbanthing-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kanbanthing-com
tags:
- Kanban
- Productivity
- Collaboration
- No Sign Up
- AI Integration
website: https://www.kanbanthing.com/
---
