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
    consent_identity: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mainspring Energy provides flexible onsite power generation solutions.
  name: Mainspring Energy API
  slug: mainspring-energy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/etagen/well-known/etagen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/etagen-well-known.yml
- group: other
  href: https://artifacts.apis.io/etagen/hosts/etagen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/etagen-hosts.yml
- group: other
  href: https://artifacts.apis.io/etagen/vendors/etagen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/etagen-vendors.yml
- group: build
  href: https://artifacts.apis.io/etagen/packages/etagen-packages.yml
  title: ''
  type: SDKs
  url: packages/etagen-packages.yml
- group: build
  href: https://artifacts.apis.io/etagen/packages/etagen-packages.yml
  title: ''
  type: Packages
  url: packages/etagen-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mainspringenergy.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mainspringenergy.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mainspringenergy.com/news/article-byop-white-paper
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MainspringEnergy
- group: auth
  href: https://artifacts.apis.io/etagen/security/etagen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etagen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mainspringenergy.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered despite probing API hosts.
  evidence:
  - status: 0
    url: https://api.mainspringenergy.com/openapi.json
  - status: 404
    url: https://www.mainspringenergy.com/openapi.json
  - status: 0
    url: https://partners.mainspringenergy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Mainspring Energy provides modular linear generator technology that delivers firm, flexible, low‑emission power on demand for data centers, utilities, enterprises and industrial customers. The company’s mission‑driven approach focuses on precision engineering, sustainability and resilience, enabling customers to control costs, increase reliability and reduce emissions through scalable on‑site power solutions.
image: https://linear-power.transforms.svdcdn.com/production/Mainspring-Homepage-Video-32-Linear-Generators_Aug-2026.webp?w=1200&h=630&q=82&auto=format%2Cavif&fit=crop&dm=1785878114&s=b52988ffde84f39644b52c0b81e92945
layout: provider
modified: '2026-12-01'
name: Mainspring Energy
nav: Providers
network: true
overview: Mainspring Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Power, Linear Generator, Sustainability, and Data Center.
random_paper: 28
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 11.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mainspring Energy Domain Security
  slug: etagen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: etagen
tags:
- Energy
- Power
- Linear Generator
- Sustainability
- Data Center
website: https://www.mainspringenergy.com
---
