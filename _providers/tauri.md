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
api_count: 0
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/tauri/cli/tauri-cli.yml
  title: ''
  type: CLI
  url: cli/tauri-cli.yml
- group: agent
  href: https://artifacts.apis.io/tauri/llms/tauri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tauri-llms.txt
- group: other
  href: https://artifacts.apis.io/tauri/hosts/tauri-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tauri-hosts.yml
- group: other
  href: https://artifacts.apis.io/tauri/vendors/tauri-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tauri-vendors.yml
- group: build
  href: https://artifacts.apis.io/tauri/packages/tauri-packages.yml
  title: ''
  type: SDKs
  url: packages/tauri-packages.yml
- group: build
  href: https://artifacts.apis.io/tauri/packages/tauri-packages.yml
  title: ''
  type: Packages
  url: packages/tauri-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://tauri.app/security/
- group: auth
  href: https://artifacts.apis.io/tauri/security/tauri-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tauri-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tauri/security/tauri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tauri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tauri.app/
- group: docs
  title: ''
  type: Documentation
  url: https://tauri.app/start/
- group: start
  title: ''
  type: GettingStarted
  url: https://tauri.app/start/
- group: docs
  title: ''
  type: APIReference
  url: https://tauri.app/reference/javascript/api/
- group: company
  title: ''
  type: Blog
  url: https://tauri.app/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tauri-apps
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/tauri
- group: operate
  title: ''
  type: ChangeLog
  url: https://tauri.app/release/
- group: other
  title: ''
  type: Governance
  url: https://tauri.app/about/governance/
coverage:
  checked: '2026-11-24'
  detail: Tauri is an open-source app framework whose developer surface is a JS/Rust library API and CLI; no hosted web API, OpenAPI, GraphQL or MCP endpoint exists on tauri.app, v1/v2.tauri.app or api.tauri.app.
  evidence:
  - status: 200
    url: https://tauri.app/llms.txt
  - status: 200
    url: https://tauri.app/reference/javascript/api/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Tauri is an open-source (MIT/Apache-2.0) framework for building small, fast, secure desktop and mobile applications with a web frontend and a Rust backend. Its developer surface is a JavaScript API (@tauri-apps/api), Rust crates, a CLI and a plugin system documented at tauri.app; it does not operate a hosted HTTP/web API, so there is no OpenAPI or other network contract to publish.
image: https://v2.tauri.app/og.png?v=1
layout: provider
modified: '2026-11-24'
name: Tauri
nav: Providers
network: true
overview: 'Tauri is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Desktop Applications, Mobile App, and Rust.


  Tauri''s developer surface includes CLI, documentation, getting-started guide, API reference, engineering blog, support, changelog, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 19.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tauri Domain Security
  slug: tauri-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tauri Vulnerability Disclosure
  slug: tauri-vulnerability-disclosure
  summary_line: no policy recorded
slug: tauri
tags:
- Company
- Open Source
- Desktop Applications
- Mobile App
- Rust
- Framework
- Developer Tools
website: https://tauri.app/
---
