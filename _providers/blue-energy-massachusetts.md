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
  href: https://artifacts.apis.io/blue-energy-massachusetts/hosts/blue-energy-massachusetts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blue-energy-massachusetts-hosts.yml
- group: other
  href: https://artifacts.apis.io/blue-energy-massachusetts/vendors/blue-energy-massachusetts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blue-energy-massachusetts-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blueenergy.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blueenergy.co/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.blueenergy.co/news
- group: auth
  href: https://artifacts.apis.io/blue-energy-massachusetts/security/blue-energy-massachusetts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-energy-massachusetts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blueenergy.co
coverage:
  checked: '2026-12-11'
  detail: No public API specification or developer portal was found on the company website.
  evidence:
  - status: 404
    url: https://www.blueenergy.co/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Blue Energy Massachusetts is a pioneering clean‑energy company that designs, builds, and finances factory‑built nuclear power plants. By standardizing nuclear plant construction, they aim to deliver modular reactors in as little as three years at a cost of $5k per kilowatt, making nuclear power financeable and repeatable on a global scale. Their mission is to scale nuclear energy this decade, providing abundant, low‑carbon electricity to accelerate the transition to a sustainable energy future.
image: https://cdn.prod.website-files.com/69e5f436e820dfabdd1c63af/69fab85dd9972e523a3ad658_OG-Image.jpg
layout: provider
modified: '2026-12-10'
name: Blue Energy Massachusetts
nav: Providers
network: true
overview: Blue Energy Massachusetts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nuclear Power, Energy Infrastructure, Prefabrication, Modular Construction, and Clean Energy.
random_paper: 20
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blue Energy Massachusetts Domain Security
  slug: blue-energy-massachusetts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blue-energy-massachusetts
tags:
- Nuclear Power
- Energy Infrastructure
- Prefabrication
- Modular Construction
- Clean Energy
website: https://blueenergy.co
---
