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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://givenergy.co.uk/software/vulnerabilitypolicy/
- group: other
  href: https://artifacts.apis.io/givenergy/hosts/givenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/givenergy-hosts.yml
- group: build
  href: https://artifacts.apis.io/givenergy/packages/givenergy-packages.yml
  title: ''
  type: SDKs
  url: packages/givenergy-packages.yml
- group: build
  href: https://artifacts.apis.io/givenergy/packages/givenergy-packages.yml
  title: ''
  type: Packages
  url: packages/givenergy-packages.yml
- group: start
  title: ''
  type: Login
  url: https://api.givenergy.cloud/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GivEnergy
- group: auth
  href: https://artifacts.apis.io/givenergy/security/givenergy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/givenergy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/givenergy/security/givenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/givenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://givenergy.cloud/
coverage:
  checked: '2026-11-17'
  detail: The provider’s website presents a JavaScript‑rendered login page with no public API documentation.
  evidence:
  - status: 200
    url: https://givenergy.cloud
  reason: partner-login
  state: gated
created: '2026-11-16'
description: GivEnergy designs, manufactures, and operates green energy storage systems for residential and commercial use. Their platform provides battery management, monitoring, and integration with solar and grid services, enabling users to store, dispatch, and optimise renewable energy. The company focuses on sustainability, reliability, and smart energy solutions for homes, businesses, and installers, offering hardware, software, and support services to help transition to clean power.
layout: provider
modified: '2026-11-16'
name: GivEnergy
nav: Providers
network: true
overview: GivEnergy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Storage, Battery, Renewables, and Sustainability.
random_paper: 16
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 13.2
      score: 10.3
      weight: 0.15
    base: 8.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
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
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/givenergy/givenergy-2026-12-08T212426.png
security:
- kind: domain-security
  name: GivEnergy Domain Security
  slug: givenergy-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GivEnergy Vulnerability Disclosure
  slug: givenergy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: givenergy
tags:
- Energy
- Storage
- Battery
- Renewables
- Sustainability
- Company
website: https://givenergy.cloud/
---
