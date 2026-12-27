---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.pennymacfinancial.com'', ''status'': 301, ''note'': ''declared website redirects to https://pfsi.pennymac.com/home/default.aspx — a different registrable domain (pennymacfinancial.com -> pennymac.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: auth
  href: https://artifacts.apis.io/pennymac-financial-services/security/pennymac-financial-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pennymac-financial-services-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pennymac
- group: company
  title: ''
  type: Website
  url: https://www.pennymacfinancial.com
- group: start
  title: ''
  type: Portal
  url: https://pfsi.pennymac.com
created: '2026-05-04'
description: PennyMac Financial Services, Inc. is a specialty financial services firm focused on the production and servicing of U.S. residential mortgage loans. The company is one of the largest mortgage lenders and servicers in the United States, providing financing to homebuyers and refinancing to existing homeowners. PennyMac operates through correspondent, consumer direct, and broker channels.
layout: provider
modified: '2026-05-04'
name: PennyMac Financial Services
nav: Providers
network: true
overview: 'PennyMac Financial Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Mortgage, Lending, and Real Estate.


  PennyMac Financial Services'' developer surface includes developer portal and 3 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 3
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 30.4
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pennymac-financial-services/pennymac-financial-services-2026-10-11T192745.png
security:
- kind: domain-security
  name: PennyMac Financial Services Domain Security
  slug: pennymac-financial-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pennymac-financial-services
tags:
- Financial Services
- Mortgage
- Lending
- Real Estate
website: https://www.pennymacfinancial.com
---
