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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/flettu-is/llms/flettu-is-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flettu-is-llms.txt
- group: agent
  href: https://artifacts.apis.io/flettu-is/well-known/flettu-is-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flettu-is-well-known.yml
- group: other
  href: https://artifacts.apis.io/flettu-is/hosts/flettu-is-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flettu-is-hosts.yml
- group: other
  href: https://artifacts.apis.io/flettu-is/vendors/flettu-is-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flettu-is-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flettu-is/security/flettu-is-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flettu-is-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flettu.is/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://flettu.is/forritarar
- group: docs
  title: ''
  type: Documentation
  url: https://flettu.is/forritarar
- group: docs
  title: ''
  type: APIReference
  url: https://flettu.is/api
- group: start
  title: ''
  type: GettingStarted
  url: https://flettu.is/leit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flettu.is/skilmalar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flettu.is/personuvernd
coverage:
  checked: '2026-11-08'
  detail: Documentation page returns HTML with no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 403
    url: https://flettu.is/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Flettu is an Icelandic data service providing searchable access to company information, annual reports, ownership structures, and public financial data of Icelandic companies and institutions. It aggregates official records with transparent sourcing, offering API and MCP endpoints for developers to query financials, owners, directors, and related entities. The platform emphasizes open access, multilingual support, and integration with AI assistants for data analysis.
image: https://flettu.is/og-image.png
layout: provider
modified: '2026-11-08'
name: Flettu
nav: Providers
network: true
overview: 'Flettu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Iceland, Data, and Finance.


  Flettu''s developer surface includes documentation, API reference, getting-started guide, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - iceland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/flettu-is/flettu-is-2026-12-08T205854.png
security:
- kind: domain-security
  name: Flettu Domain Security
  slug: flettu-is-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flettu-is
tags:
- Company
- Iceland
- Data
- Finance
website: https://flettu.is/
---
