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
  href: https://artifacts.apis.io/birch-biosciences/hosts/birch-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/birch-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/birch-biosciences/vendors/birch-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/birch-biosciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/birch-biosciences/security/birch-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/birch-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.birchbiosciences.com
coverage:
  checked: '2026-12-11'
  detail: No public API documentation or machine‑readable contract was found despite probing common API spec endpoints.
  evidence:
  - status: 0
    url: https://api.birchbiosciences.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Birch Biosciences is an AI‑native company developing engineered enzymes that act as molecular scissors to recycle plastic, enabling the manufacture of fully recycled plastic products and advancing a circular economy. Leveraging generative AI and advanced enzyme engineering, the firm creates novel plastic‑recycling technologies that aim to increase the global recycling rate, reduce carbon emissions, and lower the cost of recycled plastics for manufacturers.
image: https://cdn.prod.website-files.com/66a748f5a17fe4f7ee0bce26/675c8b46772c727746362348_Untitled%20design.jpg
layout: provider
modified: '2026-12-10'
name: Birch Biosciences
nav: Providers
network: true
overview: Birch Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enzyme Engineering, Plastic Recycling, and Circular Economy.
random_paper: 4
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Birch Biosciences Domain Security
  slug: birch-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS
slug: birch-biosciences
tags:
- Company
- Artificial Intelligence
- Enzyme Engineering
- Plastic Recycling
- Circular Economy
website: https://www.birchbiosciences.com
---
