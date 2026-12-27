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
- group: agent
  href: https://artifacts.apis.io/smart-wires-technology-sto-gogrid-sdb/llms/smart-wires-technology-sto-gogrid-sdb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smart-wires-technology-sto-gogrid-sdb-llms.txt
- group: other
  href: https://artifacts.apis.io/smart-wires-technology-sto-gogrid-sdb/hosts/smart-wires-technology-sto-gogrid-sdb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smart-wires-technology-sto-gogrid-sdb-hosts.yml
- group: other
  href: https://artifacts.apis.io/smart-wires-technology-sto-gogrid-sdb/vendors/smart-wires-technology-sto-gogrid-sdb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smart-wires-technology-sto-gogrid-sdb-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.smartwires.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartwires.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.smartwires.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://www.smartwires.com/leadership/
- group: auth
  href: https://artifacts.apis.io/smart-wires-technology-sto-gogrid-sdb/security/smart-wires-technology-sto-gogrid-sdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smart-wires-technology-sto-gogrid-sdb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartwires.com
coverage:
  checked: '2026-12-14'
  detail: No public API documentation or machine‑readable contract was found on the provider's website.
  evidence:
  - status: 200
    url: https://smartwires.com
  reason: not-a-software-company
  state: none
created: '2026-12-14'
description: Smart Wires Inc. provides advanced power flow control solutions to increase usable transmission capacity for utilities. Their SmartValve technology enables grid operators to enhance reliability and capacity without new infrastructure, offering grid‑enhancing technologies and consulting services. Founded in 2010 and based in Durham, NC, the company serves utilities worldwide with innovative grid‑capacity products and expertise.
image: https://www.smartwires.com/wp-content/uploads/2022/11/Hero-Image-Home.jpg
layout: provider
modified: '2026-12-14'
name: Smart Wires Technology Sto Gogrid Sdb
nav: Providers
network: true
overview: 'Smart Wires Technology Sto Gogrid Sdb is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Grid, Power Flow, and Utilities.


  Smart Wires Technology Sto Gogrid Sdb''s developer surface includes support and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 8.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smart Wires Technology Sto Gogrid Sdb Domain Security
  slug: smart-wires-technology-sto-gogrid-sdb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smart-wires-technology-sto-gogrid-sdb
tags:
- Company
- Energy
- Grid
- Power Flow
- Utilities
website: https://smartwires.com
---
