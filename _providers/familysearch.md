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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The FamilySearch API provides programmatic access to genealogical data, records search, and family tree management as documented on the developer portal.
  name: FamilySearch API
  slug: familysearch-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/familysearch/vendors/familysearch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/familysearch-vendors.yml
- group: agent
  href: https://artifacts.apis.io/familysearch/llms/familysearch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/familysearch-llms.txt
- group: agent
  href: https://artifacts.apis.io/familysearch/well-known/familysearch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/familysearch-well-known.yml
- group: other
  href: https://artifacts.apis.io/familysearch/hosts/familysearch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/familysearch-hosts.yml
- group: build
  href: https://artifacts.apis.io/familysearch/packages/familysearch-packages.yml
  title: ''
  type: SDKs
  url: packages/familysearch-packages.yml
- group: build
  href: https://artifacts.apis.io/familysearch/packages/familysearch-packages.yml
  title: ''
  type: Packages
  url: packages/familysearch-packages.yml
- group: start
  title: ''
  type: Login
  url: https://community.familysearch.org/en/discussions/tagged/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://developers.familysearch.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FamilySearch
- group: auth
  href: https://artifacts.apis.io/familysearch/security/familysearch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/familysearch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://familysearch.org/
coverage:
  checked: '2026-10-28'
  detail: Developer portal at https://developers.familysearch.org/ is a React app with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://developers.familysearch.org/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: FamilySearch provides a free, nonprofit genealogy platform that allows users to build, share, and explore family trees. It offers access to billions of historical records and a suite of tools for family history research. The service includes APIs that enable developers to integrate FamilySearch data and functionality into applications, supporting tasks such as searching records, retrieving person information, and managing family tree data.
layout: provider
modified: '2026-10-28'
name: FamilySearch Family Tree download + WebHints
nav: Providers
network: true
overview: 'FamilySearch Family Tree download + WebHints is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Genealogy, Family History, Non-Profit, and Data.


  FamilySearch Family Tree download + WebHints'' developer surface includes documentation and 10 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/familysearch/familysearch-2026-11-03T131825.png
security:
- kind: domain-security
  name: FamilySearch Family Tree download + WebHints Domain Security
  slug: familysearch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: familysearch
tags:
- Genealogy
- Family History
- Non-Profit
- Data
website: https://familysearch.org/
---
