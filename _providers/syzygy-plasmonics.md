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
- group: company
  title: ''
  type: Blog
  url: https://www.plasmonics.tech/blog/
- group: auth
  href: https://artifacts.apis.io/syzygy-plasmonics/security/syzygy-plasmonics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syzygy-plasmonics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plasmonics.tech/
- group: operate
  title: ''
  type: Contact
  url: https://www.plasmonics.tech/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plasmonics.tech/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plasmonics.tech/terms-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Syzygy-Plasmonics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/syzygy-plasmonics/
- group: other
  title: ''
  type: Patents
  url: https://www.plasmonics.tech/patents
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.plasmonics.tech/code-of-conduct-and-anti-corruption-policy
- group: other
  title: ''
  type: Listing
  url: https://forgeglobal.com/syzygy-plasmonics_stock/
- group: commercial
  href: https://artifacts.apis.io/syzygy-plasmonics/terms/syzygy-plasmonics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/syzygy-plasmonics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/syzygy-plasmonics/privacy/syzygy-plasmonics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/syzygy-plasmonics-privacy-policy.yml
coverage:
  checked: '2026-08-29'
  detail: Syzygy Plasmonics sells photocatalytic reactor hardware and SAF process licenses — its entire web presence is a single Next.js marketing page whose nav is SAF Solutions / Technology / Projects / Contact Us, with no developer, docs, or API section, no api./docs./developer. subdomain in DNS, and a GitHub org (Syzygy-Plasmonics) that has existed since 2020 with zero public repositories.
  evidence:
  - status: 200
    url: https://www.plasmonics.tech/
  - status: 404
    url: https://www.plasmonics.tech/openapi.json
  - status: 404
    url: https://www.plasmonics.tech/llms.txt
  - status: 200
    url: https://www.plasmonics.tech/.well-known/api-catalog
  - status: 404
    url: https://www.plasmonics.tech/.well-known/agent-card.json
  - status: 0
    url: https://api.plasmonics.tech/
  - status: 200
    url: https://github.com/Syzygy-Plasmonics
  reason: not-a-software-company
  state: none
created: '2026-08-29'
description: 'Syzygy Plasmonics is a Houston, Texas deep-decarbonization company commercializing photocatalytic chemical manufacturing. Its Rigel reactor cell uses photonic energy from renewable electricity in place of combustion heat to drive reforming reactions, and its NovaSAF / GHG e-Reforming pathway converts waste biogas into low-carbon sustainable aviation fuel, independently assessed as eligible for both ISCC EU RFNBO and Advanced BioSAF certification. Adjacent targets include hydrogen from ammonia e-cracking, syngas, methanol, butadiene and other commodity chemicals, sold as reactor hardware plus a licensing and front-end engineering support package. Syzygy is a hardware and process-licensing business, not a software vendor: as of 2026-08-29 it publishes no developer portal, API reference, SDK, or machine-readable specification of any kind.'
image: https://www.plasmonics.tech/Logo-Desktop-W.svg
layout: provider
modified: '2026-10-06'
name: Syzygy Plasmonics
nav: Providers
network: true
overview: 'Syzygy Plasmonics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Cleantech, Hydrogen, and Sustainable Aviation Fuel.


  Syzygy Plasmonics'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/syzygy-plasmonics/syzygy-plasmonics-2026-09-02T161649.png
security:
- kind: domain-security
  name: Syzygy Plasmonics Domain Security
  slug: syzygy-plasmonics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: syzygy-plasmonics
tags:
- Company
- Energy
- Cleantech
- Hydrogen
- Sustainable Aviation Fuel
- Chemicals
- Decarbonization
- Manufacturing
- Photocatalysis
website: https://www.plasmonics.tech/
---
