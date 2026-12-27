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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to 99 finance calculator endpoints via the Model Context Protocol (MCP).
  name: Nestegg MCP API
  slug: nestegg-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nestegg-money/llms/nestegg-money-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nestegg-money-llms.txt
- group: other
  href: https://artifacts.apis.io/nestegg-money/hosts/nestegg-money-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nestegg-money-hosts.yml
- group: other
  href: https://artifacts.apis.io/nestegg-money/vendors/nestegg-money-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nestegg-money-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nestegg.money/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nestegg.money/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://nestegg.money/docs/calculators.md
- group: auth
  href: https://artifacts.apis.io/nestegg-money/security/nestegg-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nestegg-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nestegg.money/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite public documentation pages.
  evidence:
  - status: 200
    url: https://nestegg.money/.well-known/mcp.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nestegg provides a private net‑worth tracking service that runs entirely in the browser. Users input their assets and salary, which are encrypted locally and never leave the device. The platform offers calculators for loans, mortgages, investments, and salary forecasting, all without requiring email or passwords. It also exposes a Model Context Protocol (MCP) API for developers to access 99 finance calculators, enabling integration of its financial math into external applications.
layout: provider
modified: '2026-11-19'
name: Nestegg
nav: Providers
network: true
overview: 'Nestegg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Personal Finance, Net Worth, Calculator, and Privacy.


  Nestegg''s developer surface includes documentation and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nestegg Domain Security
  slug: nestegg-money-domain-security
  summary_line: TLSv1.3
slug: nestegg-money
tags:
- Finance
- Personal Finance
- Net Worth
- Calculator
- Privacy
website: https://nestegg.money/
---
