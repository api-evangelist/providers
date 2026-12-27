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
    cli: quarter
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/ironcalc/cli/ironcalc-cli.yml
  title: ''
  type: CLI
  url: cli/ironcalc-cli.yml
- group: other
  href: https://artifacts.apis.io/ironcalc/hosts/ironcalc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ironcalc-hosts.yml
- group: other
  href: https://artifacts.apis.io/ironcalc/vendors/ironcalc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ironcalc-vendors.yml
- group: build
  href: https://artifacts.apis.io/ironcalc/packages/ironcalc-packages.yml
  title: ''
  type: SDKs
  url: packages/ironcalc-packages.yml
- group: build
  href: https://artifacts.apis.io/ironcalc/packages/ironcalc-packages.yml
  title: ''
  type: Packages
  url: packages/ironcalc-packages.yml
- group: auth
  href: https://artifacts.apis.io/ironcalc/security/ironcalc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironcalc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ironcalc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ironcalc.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.ironcalc.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ironcalc
- group: start
  title: ''
  type: Login
  url: https://app.ironcalc.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ironcalc.com/legal/privacy.html
- group: operate
  title: ''
  type: Roadmap
  url: https://www.ironcalc.com/roadmap.html
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ironcalc/ironcalc
coverage:
  checked: '2026-11-24'
  detail: IronCalc ships an open-source spreadsheet engine as Rust/Python/npm packages and a TUI; there is no hosted HTTP API, OpenAPI, MCP or llms.txt on its hosts.
  evidence:
  - status: 200
    url: https://docs.ironcalc.com/programming/about.html
  - status: 404
    url: https://docs.ironcalc.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: IronCalc (IronCalc GmbH) builds an open-source spreadsheet engine and ecosystem written in Rust, MIT/Apache 2.0 licensed, that runs natively or as WebAssembly in the browser. It is used as a standalone web spreadsheet (app.ironcalc.com), a terminal app (Tironcalc) or embedded programmatically through Rust crates, Python bindings and npm/WASM packages. It publishes no hosted HTTP API. Backed by Horizon Europe and the NLnet Foundation.
image: https://www.ironcalc.com/images/ironcalc-og.png
layout: provider
modified: '2026-11-24'
name: IronCalc
nav: Providers
network: true
overview: 'IronCalc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spreadsheets, Open Source, Rust, and WebAssembly.


  IronCalc''s developer surface includes CLI, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: IronCalc Plans Pricing
  plan_count: 0
  slug: ironcalc-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: IronCalc Rate Limits
  slug: ironcalc-rate-limits
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.08
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ironcalc/ironcalc-2026-12-08T221310.png
security:
- kind: domain-security
  name: IronCalc Domain Security
  slug: ironcalc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ironcalc
tags:
- Company
- Spreadsheets
- Open Source
- Rust
- WebAssembly
- SDK
website: https://www.ironcalc.com/
---
