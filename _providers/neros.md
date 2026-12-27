---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
    error_semantics: documented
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: APEX is Neros Technologies' open, MIT-licensed plug-and-play protocol for connecting drone platforms (hosts) and payloads (devices) over a standard 10-pin connector. The core protocol is class-agnosti
  name: APEX — Adaptive Payload EXchange
  slug: apex
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Neros-Technologies/APEX/issues
- group: company
  title: ''
  type: Website
  url: https://www.neros.tech/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Neros-Technologies
- group: company
  title: ''
  type: Blog
  url: https://www.neros.tech/news
- group: operate
  title: ''
  type: Support
  url: mailto:info@neros.tech
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neros.tech/legal/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/neros_stock/
- group: build
  href: https://artifacts.apis.io/neros/packages/neros-packages.yml
  title: ''
  type: Packages
  url: packages/neros-packages.yml
- group: build
  href: https://artifacts.apis.io/neros/packages/neros-packages.yml
  title: ''
  type: SDKs
  url: packages/neros-packages.yml
- group: design
  href: https://artifacts.apis.io/neros/conventions/neros-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neros-conventions.yml
- group: design
  href: https://artifacts.apis.io/neros/errors/neros-apex-status-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/neros-apex-status-codes.yml
- group: design
  href: https://artifacts.apis.io/neros/lifecycle/neros-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neros-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/neros/changelog/neros-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neros-changelog.yml
- group: design
  href: https://artifacts.apis.io/neros/data-model/neros-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neros-data-model.yml
- group: design
  href: https://artifacts.apis.io/neros/conformance/neros-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neros-conformance.yml
- group: auth
  href: https://artifacts.apis.io/neros/conformance/neros-conformance.yml
  title: ''
  type: Compliance
  url: conformance/neros-conformance.yml
- group: start
  href: https://artifacts.apis.io/neros/sandbox/neros-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/neros-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/neros/llms/neros-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neros-llms.txt
- group: auth
  href: https://artifacts.apis.io/neros/security/neros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neros-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/neros/terms/neros-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neros-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neros/privacy/neros-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neros-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/neros/data-license/neros-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/neros-data-license.yml
created: '2026-08-04'
description: Neros Technologies is an American defense manufacturer founded in 2023 and headquartered in El Segundo, California, that designs and mass-produces low-cost, attritable first-person-view (FPV) drones and ground control stations for Western military forces. Its product line includes the ARCHER FPV airframe, ARCHER STRIKE, and the CROSSBOW and LONGBOW ground control stations, built on in-house flight control, powertrain, and radio hardware for electronic-warfare resistance. Neros publishes no public web API; its machine-readable interface contribution is APEX (Adaptive Payload EXchange), an open, MIT-licensed, plug-and-play UART protocol and mechanical connector standard for drone host/payload interoperability, with a C99 reference implementation and a hardware development kit published on GitHub.
image: https://cdn.prod.website-files.com/65c24ca07768af3ed05a9982/65c28f5597ed1e93b45a67a3_webclip.png
layout: provider
modified: '2026-08-04'
name: Neros
nav: Providers
network: true
overview: 'Neros is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Drones, Unmanned Systems, and UAV.


  Neros'' developer surface includes engineering blog, support, changelog, sandbox, and 18 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neros/neros-2026-08-07T184905.png
security:
- kind: domain-security
  name: Neros Domain Security
  slug: neros-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neros
tags:
- Company
- Defense
- Drones
- Unmanned Systems
- UAV
- Aerospace
- Robotics
- Hardware
- Manufacturing
- Protocol
- Open Source
- Embedded
website: https://www.neros.tech/
---
