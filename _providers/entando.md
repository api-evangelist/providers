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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: build
  href: https://artifacts.apis.io/entando/cli/entando-cli.yml
  title: ''
  type: CLI
  url: cli/entando-cli.yml
- group: other
  href: https://artifacts.apis.io/entando/hosts/entando-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entando-hosts.yml
- group: other
  href: https://artifacts.apis.io/entando/vendors/entando-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entando-vendors.yml
- group: build
  href: https://artifacts.apis.io/entando/packages/entando-packages.yml
  title: ''
  type: SDKs
  url: packages/entando-packages.yml
- group: build
  href: https://artifacts.apis.io/entando/packages/entando-packages.yml
  title: ''
  type: Packages
  url: packages/entando-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entando.com/privacy-policy/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.entando.com/v7.3/docs/reference/local-tips-and-tricks.html
- group: auth
  href: https://artifacts.apis.io/entando/security/entando-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entando-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entando.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.entando.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.entando.com/v7.3/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.entando.com/v7.3/docs/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/entando
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://entando.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Entando is a composable application platform that enables enterprises to build, deploy, and manage digital applications using low‑code and modular components. The company provides a cloud‑native, micro‑services‑based architecture, a marketplace of packaged business capabilities, and extensive developer resources. Entando’s solutions help organizations accelerate time‑to‑market, improve scalability, and reduce operational complexity across industries.
layout: provider
modified: '2026-12-01'
name: Entando
nav: Providers
network: true
overview: 'Entando is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Composable Platform, Low-Code, Enterprise Software, Digital Experience, and Cloud-Native.


  Entando''s developer surface includes CLI, API reference, documentation, getting-started guide, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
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
security:
- kind: domain-security
  name: Entando Domain Security
  slug: entando-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: entando
tags:
- Composable Platform
- Low-Code
- Enterprise Software
- Digital Experience
- Cloud-Native
website: https://entando.com/
---
