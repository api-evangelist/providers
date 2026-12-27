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
    auth_clarity: served
    cli: false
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to city data functions such as address profiles, crime statistics, budget information, and more.
  name: City Data API
  slug: city-data-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/adamwanninger-com/mcp/adamwanninger-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/adamwanninger-com-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/adamwanninger-com/hosts/adamwanninger-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adamwanninger-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adamwanninger-com/vendors/adamwanninger-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adamwanninger-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/adamwanninger-com/security/adamwanninger-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adamwanninger-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adamwanninger.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adamwanninger.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adamwanninger.com/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ajwann
- group: commercial
  href: https://artifacts.apis.io/adamwanninger-com/terms/adamwanninger-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adamwanninger-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adamwanninger-com/privacy/adamwanninger-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adamwanninger-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/adamwanninger-com/data-license/adamwanninger-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adamwanninger-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: No machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC spec is publicly accessible; attempts to fetch common spec URLs returned 503 or were blocked.
  evidence:
  - status: 0
    url: https://api.adamwanninger.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Adam Wanninger operates a suite of Model Context Protocol (MCP) servers that expose public transit, city data, and other municipal information as AI‑ready tools. Hosted at queenscoach.adamwanninger.com and queensestate.adamwanninger.com, these servers let assistants retrieve real‑time bus arrivals, schedule timetables, address profiles, crime statistics, and budget data. The site also provides links to source code on GitHub and packages on PyPI, emphasizing open‑source transparency and community‑driven development.
image: https://placehold.co/600x400
layout: provider
modified: '2026-10-29'
name: adamwanninger-com
nav: Providers
network: true
overview: adamwanninger-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Transit, Open Data, AI Tools, and City-Data.
plans:
- name: adamwanninger-com Plans Pricing
  plan_count: 0
  slug: adamwanninger-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: adamwanninger-com Rate Limits
  slug: adamwanninger-com-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 12.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adamwanninger-com/adamwanninger-com-2026-11-03T120232.png
security:
- kind: authentication
  name: adamwanninger-com Authentication
  slug: adamwanninger-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: adamwanninger-com Domain Security
  slug: adamwanninger-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adamwanninger-com
tags:
- MCP
- Transit
- Open Data
- AI Tools
- City-Data
- Company
website: https://adamwanninger.com/
---
