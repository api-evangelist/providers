---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fmc-technologies/security/fmc-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fmc-technologies-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FMCTechnologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fmc-technologies
- group: company
  title: ''
  type: Website
  url: https://www.technipfmc.com
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.fmc-technologies.com
- group: company
  title: ''
  type: About
  url: https://www.technipfmc.com/about-us/
created: '2026-03-24'
description: FMC Technologies was a Houston-based energy services and equipment company serving the upstream oil and gas industry, particularly subsea, surface, and measurement solutions for hydrocarbon production. In January 2017 FMC Technologies completed its merger with Technip to form TechnipFMC, a global energy services company serving the subsea, surface, and offshore project markets. This repository tracks the legacy FMC Technologies brand and any successor APIs, developer tools, and machine-readable artifacts associated with the merged TechnipFMC entity. No public APIs or developer programs are currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fmc-technologies.png
layout: provider
modified: '2026-04-28'
name: FMC Technologies (now TechnipFMC)
nav: Providers
network: true
overview: FMC Technologies (now TechnipFMC) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oil and Gas, Subsea, Industrial, and Fortune 1000.
press:
- date: ''
  title: U.S. Company FMC Technologies to Merge With France's Technip
  url: https://www.taxnotes.com/tax-notes-today-federal/cross-border-mergers-and-acquisitions/us-company-fmc-technologies-merge-frances-technip/2016/05/23/g5g5
- date: ''
  title: Semiconductor pioneer FMC raises €100 million to set new ...
  url: https://www.prnewswire.com/news-releases/semiconductor-pioneer-fmc-raises-100-million-to-set-new-standards-for-memory-chips-302614406.html
- date: ''
  title: FMC Technologies and Technip Complete Forsys Subsea - T&B
  url: https://tbpetroleum.com.br/noticia/fmc-technologies-and-technip-complete-forsys-subsea/?page=2
- date: ''
  title: FMC Raises €100M to Set New Standards for Memory Chips
  url: https://www.hpcwire.com/off-the-wire/fmc-raises-e100m-to-set-new-standards-for-memory-chips/
- date: ''
  title: Technip, FMC Technologies Complete Merger
  url: https://www.rigzone.com/news/technip_fmc_technologies_complete_merger-17-jan-2017-148145-article/
random_paper: 39
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.88
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fmc-technologies/fmc-technologies-2026-06-20T181350.png
security:
- kind: domain-security
  name: FMC Technologies (now TechnipFMC) Domain Security
  slug: fmc-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fmc-technologies
tags:
- Energy
- Oil and Gas
- Subsea
- Industrial
- Fortune 1000
website: https://www.technipfmc.com
---
