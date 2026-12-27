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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/westernlng/hosts/westernlng-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/westernlng-hosts.yml
- group: other
  href: https://artifacts.apis.io/westernlng/vendors/westernlng-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/westernlng-vendors.yml
- group: auth
  href: https://artifacts.apis.io/westernlng/security/westernlng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westernlng-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.westernlng.com/
- group: company
  title: ''
  type: About
  url: https://www.westernlng.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.westernlng.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.westernlng.com/contact
coverage:
  checked: '2026-12-25'
  detail: Western LNG is an LNG export-project developer (Ksi Lisims LNG, PRGT pipeline); www.westernlng.com links only About, News and Contact pages with no developer portal, docs or API, and pre-flight contract probes on www.westernlng.com and api.westernlng.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.westernlng.com/
  - status: 200
    url: https://www.westernlng.com/about
  - status: 200
    url: https://www.westernlng.com/contact
  reason: not-a-software-company
  state: none
created: '2026-12-25'
description: Western LNG is a Houston-based developer of North American liquefied natural gas export facilities. With its partners the Nisga'a Nation and Rockies LNG it is developing the Ksi Lisims LNG floating liquefaction project near Gingolx, British Columbia, and the Prince Rupert Gas Transmission (PRGT) pipeline, delivering Western Canadian natural gas to Asian and European markets. The company publishes no public developer API.
image: https://cdn.prod.website-files.com/5b9bdfb91f811f49d238d14b/5bb12f6dc110e4a2f0802e41_logo_shadow_2.svg
layout: provider
modified: '2026-12-25'
name: Western LNG
nav: Providers
network: true
overview: 'Western LNG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Liquefied Natural Gas, Natural Gas, and Pipelines.


  Western LNG''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 13.2
      score: 3.8
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Western LNG Domain Security
  slug: westernlng-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: westernlng
tags:
- Company
- Energy
- Liquefied Natural Gas
- Natural Gas
- Pipelines
- Infrastructure
- Canada
website: https://www.westernlng.com/
---
