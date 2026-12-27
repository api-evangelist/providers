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
  href: https://artifacts.apis.io/atlas-copco/hosts/atlas-copco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlas-copco-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlas-copco/vendors/atlas-copco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlas-copco-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atlascopco.com/en-uk/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.atlascopco.com/fr-dz/compressors/service/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.atlascopco.com/fr-dz/news
- group: company
  title: ''
  type: Blog
  url: https://www.atlascopco.com/fr-dz/rental/resources/blog
- group: auth
  href: https://artifacts.apis.io/atlas-copco/security/atlas-copco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas-copco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlascopco.com/
coverage:
  checked: '2026-10-15'
  detail: No OpenAPI or other machine-readable spec found on api.atlascopco.com.
  evidence:
  - status: 0
    url: https://api.atlascopco.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: Atlas Copco is a global industrial company that provides sustainable productivity solutions, including compressors, vacuum solutions, generators, pumps, power tools, and assembly systems. With a presence in over 180 markets, it focuses on innovation, energy efficiency, and digital services to help customers improve performance and reduce environmental impact. The company’s extensive portfolio serves industries such as manufacturing, construction, mining, and automotive, delivering equipment and services that enhance operational efficiency and reliability.
layout: provider
modified: '2026-10-14'
name: Atlas Copco
nav: Providers
network: true
overview: 'Atlas Copco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Manufacturing, Energy, and Tools.


  Atlas Copco''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlas-copco/atlas-copco-2026-11-03T121250.png
security:
- kind: domain-security
  name: Atlas Copco Domain Security
  slug: atlas-copco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlas-copco
tags:
- Company
- Industrial
- Manufacturing
- Energy
- Tools
website: https://atlascopco.com/
---
