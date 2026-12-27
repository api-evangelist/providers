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
  href: https://artifacts.apis.io/bnovatetechnologies/llms/bnovatetechnologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bnovatetechnologies-llms.txt
- group: other
  href: https://artifacts.apis.io/bnovatetechnologies/hosts/bnovatetechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bnovatetechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/bnovatetechnologies/vendors/bnovatetechnologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bnovatetechnologies-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bnovate.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bnovate.com/press
- group: auth
  href: https://artifacts.apis.io/bnovatetechnologies/security/bnovatetechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bnovatetechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bnovate.com
- group: other
  href: https://artifacts.apis.io/bnovatetechnologies/privacy/bnovatetechnologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bnovatetechnologies-privacy-policy.yml
coverage:
  checked: '2026-09-29'
  detail: OpenAPI spec not found at standard endpoints on api.bnovate.com (all returned 404).
  evidence:
  - status: 404
    url: https://api.bnovate.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-29'
description: bNovate Technologies is a Swiss technology company specializing in real-time microbiological water monitoring. It provides automated flow cytometry solutions for continuous, rapid detection of microbial contamination in drinking water, wastewater, pharmaceutical, food & beverage, and industrial water systems, helping customers improve safety, compliance, and operational efficiency.
image: https://static.wixstatic.com/media/05f6a1_b2d5f9aa01f04b3ca8ebd5e42d185e90~mv2.jpg/v1/fill/w_1063,h_709,al_c/05f6a1_b2d5f9aa01f04b3ca8ebd5e42d185e90~mv2.jpg
layout: provider
modified: '2026-09-29'
name: Bnovatetechnologies
nav: Providers
network: true
overview: Bnovatetechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water, Monitoring, Microbiology, and Automation.
random_paper: 35
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.9
  provenance:
    mcp: unknown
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
  name: Bnovatetechnologies Domain Security
  slug: bnovatetechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bnovatetechnologies
tags:
- Company
- Water
- Monitoring
- Microbiology
- Automation
website: https://www.bnovate.com
---
