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
  href: https://artifacts.apis.io/astroenergy-ai/hosts/astroenergy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astroenergy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/astroenergy-ai/vendors/astroenergy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astroenergy-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/astroenergy-ai/security/astroenergy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astroenergy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.astroenergyco.com/
- group: operate
  title: ''
  type: Support
  url: https://www.astroenergyco.com/contact
coverage:
  checked: '2026-12-09'
  detail: Astro Energy is a Texas utility-scale solar and battery storage land developer whose only web presence is a four-page marketing site (astroenergy.ai redirects to astroenergyco.com) with no docs, API host, llms.txt or machine-readable contract, and /docs returns its 404 page.
  evidence:
  - status: 200
    url: https://www.astroenergy.ai/
  - status: 200
    url: https://www.astroenergyco.com/about
  - status: 404
    url: https://www.astroenergyco.com/docs
  - status: 404
    url: https://www.astroenergyco.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-09'
description: Astro Energy develops utility‑scale solar and battery storage projects in Texas for landowners. It offers land lease agreements that provide steady, long‑term income for up to 45 years while allowing the land to remain functional during a typical 36‑48 month development period. The company emphasizes transparent partnerships, fair terms, and deep expertise in ERCOT energy markets.
image: https://www.astroenergyco.com/assets/astro-energy-logo-BiImdGJ8.svg
layout: provider
modified: '2026-12-09'
name: Astro Energy
nav: Providers
network: true
overview: 'Astro Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solar, Battery Storage, Land Partnerships, Energy Development, and Texas.


  Astro Energy''s developer surface includes support and 4 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.92
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Astro Energy Domain Security
  slug: astroenergy-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: astroenergy-ai
tags:
- Solar
- Battery Storage
- Land Partnerships
- Energy Development
- Texas
- Renewable Energy
website: https://www.astroenergyco.com/
---
