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
  href: https://artifacts.apis.io/dtcc/hosts/dtcc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dtcc-hosts.yml
- group: other
  href: https://artifacts.apis.io/dtcc/vendors/dtcc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dtcc-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.dtcc.com/about/leadership
- group: auth
  href: https://artifacts.apis.io/dtcc/security/dtcc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dtcc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dtcc.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.dtcc.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.dtcc.com
- group: operate
  title: ''
  type: Support
  url: https://www.dtcc.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dtcc.com/terms.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dtcc.com/privacy.php
coverage:
  checked: '2026-12-13'
  detail: The provider's developer portal returns an HTML login page for /openapi.json, with no OpenAPI spec available.
  evidence:
  - status: 200
    url: https://portal.dtcc.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-12-13'
description: The Depository Trust & Clearing Corporation (DTCC) is the premier post‑trade market infrastructure provider, delivering automation, centralisation, standardisation and streamlining of critical financial market processes. It safeguards trillions of dollars in securities, processes quadrillions of transactions annually, and serves client firms across 95 countries, supporting clearing, settlement, data, digital assets and consulting services.
image: https://files.dtcc.com/images/assets/Open_Hero+Video_still.png/Zz02OWE5MWU0YWE3YjIxMWYxYWNhM2YyMjM4Mzg5NWY3Ng==
layout: provider
modified: '2026-12-13'
name: Dtcc
nav: Providers
network: true
overview: 'Dtcc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clearing, Settlement, Trade Processing, Digital Assets, and Asset Services.


  Dtcc''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dtcc Domain Security
  slug: dtcc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dtcc
tags:
- Clearing
- Settlement
- Trade Processing
- Digital Assets
- Asset Services
- Wealth Investment
- Repository
- Data Services
website: https://dtcc.com
---
