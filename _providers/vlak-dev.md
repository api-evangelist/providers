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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Vlak provides a design system API documented at https://vlak.dev/docs/
  name: Vlak API
  slug: vlak-api
artifact_total: 2
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://vlak.dev/docs
- group: agent
  href: https://artifacts.apis.io/vlak-dev/llms/vlak-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vlak-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/vlak-dev/hosts/vlak-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vlak-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/vlak-dev/vendors/vlak-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vlak-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/vlak-dev/packages/vlak-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/vlak-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/vlak-dev/packages/vlak-dev-packages.yml
  title: ''
  type: Packages
  url: packages/vlak-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vlak.dev/terms/
- group: start
  title: ''
  type: Sandbox
  url: https://vlak.dev/ai/sandbox/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vlak.dev/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://vlak.dev/interfaces/press/
- group: auth
  href: https://artifacts.apis.io/vlak-dev/security/vlak-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vlak-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vlak.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://vlak.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://vlak.dev/docs/
- group: company
  title: ''
  type: About
  url: https://vlak.dev/about/
coverage:
  checked: '2026-11-28'
  detail: Documentation is available at https://vlak.dev/docs/ but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://vlak.dev/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Vlak is a minimal design system for product exploration, offering a collection of UI components, AI interfaces, and documentation to help developers prototype and build software interfaces quickly. The platform emphasizes simplicity, modularity, and accessibility, providing tools for forms, tables, navigation, and state management, all styled with a clean, Dutch‑inspired aesthetic. Vlak aims to streamline the design workflow for developers and designers alike, supporting integration with various front‑end frameworks and facilitating rapid iteration.
image: https://vlak.dev/opengraph-image
layout: provider
modified: '2026-11-28'
name: Vlak
nav: Providers
network: true
overview: 'Vlak is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design Systems, React, UI Components, CSS, and Prototyping.


  Vlak''s developer surface includes getting-started guide, sandbox, documentation, API reference, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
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
  name: Vlak Domain Security
  slug: vlak-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vlak-dev
tags:
- Design Systems
- React
- UI Components
- CSS
- Prototyping
website: https://vlak.dev/
---
