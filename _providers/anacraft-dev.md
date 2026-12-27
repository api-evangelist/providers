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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
- description: Ask your Google Analytics questions in plain English through an MCP server. Create a GA4 property and its tag from the dashboard, audit what it is measuring, and read it on a free terminal dashboard.
  name: anacraft MCP Server
  slug: anacraft-mcp
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/anacraft-dev/hosts/anacraft-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anacraft-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/anacraft-dev/vendors/anacraft-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anacraft-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/anacraft-dev/security/anacraft-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anacraft-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anacraft.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://anacraft.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anacraft.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anacraft.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/anacraft-dev/terms/anacraft-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anacraft-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anacraft-dev/privacy/anacraft-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anacraft-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anacraft-dev/eligibility/anacraft-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anacraft-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anacraft-dev/data-license/anacraft-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anacraft-dev-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No public machine‑readable API contract (OpenAPI/GraphQL/etc.) is published; only a web UI is available.
  evidence:
  - status: 200
    url: https://anacraft.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: anacraft provides a conversational Google Analytics assistant powered by a Machine‑Control‑Protocol (MCP) server. Users can ask natural‑language questions about their GA4 data, generate one‑shot reports, and manage properties via a terminal‑style dashboard. The service runs entirely locally in the browser, without telemetry or server‑side data collection, and offers free basic dashboards with optional paid plans for advanced monitoring, alerts, and automation. It is open‑source software released under the Apache License 2.0.
image: https://anacraft.dev/dash.png
layout: provider
modified: '2026-11-01'
name: anacraft
nav: Providers
network: true
overview: 'anacraft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Google Analytics, MCP, Open Source, and Dashboards.


  anacraft''s developer surface includes pricing and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 13.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    conformance: unknown
    mcp: derived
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
screenshot: https://apis.io/screenshots/anacraft-dev/anacraft-dev-2026-12-08T192206.png
security:
- kind: authentication
  name: anacraft Authentication
  slug: anacraft-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: anacraft Domain Security
  slug: anacraft-dev-domain-security
  summary_line: TLSv1.3
slug: anacraft-dev
tags:
- Analytics
- Google Analytics
- MCP
- Open Source
- Dashboards
- Company
website: https://anacraft.dev/
---
