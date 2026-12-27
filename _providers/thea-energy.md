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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/thea-energy/security/thea-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thea-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thea.energy/
- group: company
  title: ''
  type: About
  url: https://thea.energy/about-us/
- group: other
  title: ''
  type: Team
  url: https://thea.energy/about-us/
- group: company
  title: ''
  type: Careers
  url: https://thea.energy/careers/
- group: operate
  title: ''
  type: Contact
  url: https://thea.energy/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://thea.energy/media-press/
- group: company
  title: ''
  type: BlogFeeds
  url: https://thea.energy/feed/
- group: operate
  title: ''
  type: PressReleases
  url: https://thea.energy/press-release/
- group: other
  title: ''
  type: Research
  url: https://thea.energy/presentations-and-publications/
- group: company
  title: ''
  type: Partners
  url: https://thea.energy/partnerships/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Thea-Energy
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/Thea-Energy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thea.energy/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thea.energy/privacy-policy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TheaEnergy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thea
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/thea-energy_stock/
- group: build
  href: https://artifacts.apis.io/thea-energy/packages/thea-energy-packages.yml
  title: ''
  type: Packages
  url: packages/thea-energy-packages.yml
- group: agent
  href: https://artifacts.apis.io/thea-energy/llms/thea-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thea-energy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/thea-energy/terms/thea-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thea-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thea-energy/privacy/thea-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thea-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thea-energy/eligibility/thea-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thea-energy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thea-energy/ai-preferences/thea-energy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thea-energy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thea-energy/data-license/thea-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thea-energy-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Thea Energy builds fusion power plant hardware — planar-coil stellarator magnets and the Eos machine — and its control software is internal to the device, so there is nothing to expose as an API; thea.energy is a WordPress marketing site with no /developers, no /api, and no api./docs./developer. subdomain in DNS at all.
  evidence:
  - status: 404
    url: https://thea.energy/developers
  - status: 404
    url: https://thea.energy/openapi.json
  - status: 404
    url: https://thea.energy/llms.txt
  - status: 404
    url: https://thea.energy/.well-known/agent-card.json
  - status: 0
    url: https://api.thea.energy/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Thea Energy, Inc. is a fusion energy company headquartered in Kearny, New Jersey, founded in 2022 on stellarator physics and engineering developed at Princeton University and the Princeton Plasma Physics Laboratory. Thea is reinventing the stellarator by replacing complex, hand-wound 3D modular coils with a phased array of simple planar electromagnetic coils, moving the complexity of shaping the magnetic field out of the hardware and into a software control stack that can be tuned over an asset's lifetime. Its first integrated machine, Eos, is a steady-state, neutron-producing stellarator; the follow-on Helios is intended to be an electricity-producing plant. The company raised a $100M Series B in May 2026 led by Thomas Tull's US Innovative Technology Fund, and the U.S. Department of Energy has certified its power plant preconceptual design milestone. Thea publishes no public API, developer portal, or machine-readable contract; its only public software surface is a small set
  of open-source nuclear-engineering and simulation libraries on GitHub.
image: https://thea.energy/wp-content/uploads/2023/04/cropped-favicon-192x192.png
layout: provider
modified: '2026-08-05'
name: Thea Energy
nav: Providers
network: true
overview: 'Thea Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Fusion Energy, Nuclear Fusion, and Stellarator.


  Thea Energy''s developer surface includes engineering blog and 24 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.2
      score: 9.8
      weight: 0.15
    base: 12.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thea-energy/thea-energy-2026-09-02T163418.png
security:
- kind: domain-security
  name: Thea Energy Domain Security
  slug: thea-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: thea-energy
tags:
- Company
- Energy
- Fusion Energy
- Nuclear Fusion
- Stellarator
- Clean Energy
- Scientific Computing
- Simulation
- Open Source
- Deep Tech
- New Jersey
website: https://thea.energy/
---
