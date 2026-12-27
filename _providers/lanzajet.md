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
- group: auth
  href: https://artifacts.apis.io/lanzajet/security/lanzajet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lanzajet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lanzajet.com/
- group: company
  title: ''
  type: About
  url: https://www.lanzajet.com/about
- group: other
  title: ''
  type: Technology
  url: https://www.lanzajet.com/technology
- group: other
  title: ''
  type: Products
  url: https://www.lanzajet.com/sustainable-fuels
- group: other
  title: ''
  type: Projects
  url: https://www.lanzajet.com/projects-services
- group: company
  title: ''
  type: News
  url: https://www.lanzajet.com/news-insights
- group: company
  title: ''
  type: Careers
  url: https://www.lanzajet.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.lanzajet.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lanzajet.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lanzajet.com/privacy-policy
- group: other
  title: ''
  type: Patents
  url: https://www.lanzajet.com/patents
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.lanzajet.com/cobc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lanzajet
- group: company
  title: ''
  type: Twitter
  url: https://x.com/LanzaJet
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/lanzajet_stock/
- group: agent
  href: https://artifacts.apis.io/lanzajet/well-known/lanzajet-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/lanzajet-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lanzajet/llms/lanzajet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lanzajet-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lanzajet/terms/lanzajet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lanzajet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lanzajet/privacy/lanzajet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lanzajet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lanzajet/eligibility/lanzajet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lanzajet-eligibility.yml
created: '2026-08-04'
description: 'LanzaJet is a sustainable fuels technology company, headquartered at 520 Lake Cook Road, Deerfield, Illinois, that produces and licenses sustainable aviation fuel (SAF) and renewable diesel. Founded in 2020 as a spin-out of LanzaTech with Suncor and Mitsui, and later backed by Shell, British Airways, Southwest Airlines, Microsoft''s Climate Innovation Fund, Breakthrough Energy, Groupe ADP, MUFG and All Nippon Airways, the company commercializes a patented Alcohol-to-Jet (ATJ) process that converts ethanol into synthetic paraffinic kerosene through a continuous catalytic reaction, reaching roughly 90% hydrocarbon selectivity to jet fuel and converting about 98% of the ethanol carbon into salable product. The ATJ pathway was approved by ASTM International in 2018. LanzaJet Freedom Pines Fuels in Soperton, Georgia — opened in 2024 — is the world''s first commercial ethanol-to-jet SAF plant, producing roughly 10 million gallons of SAF and renewable diesel a year, and the company
  is developing Project Speedbird in the UK alongside a CirculAir joint solution with LanzaTech that widens the feedstock base to municipal solid waste, agricultural residues and industrial off-gases via gas fermentation. LanzaJet sells technology licenses, project development and engineering services and fuel offtake rather than software: as of this profiling pass it publishes no public developer portal, no API reference, no SDKs, and no machine-readable API contract of any kind, and every /.well-known/ discovery probe against its web host returned 404.'
image: https://lanza-jet.transforms.svdcdn.com/production/general/meta.jpg?w=1200&h=630&q=82&auto=format&fit=crop&dm=1698097311&s=0ed8f3d6f3c4af13d5bc51f31185aa9e
layout: provider
modified: '2026-08-04'
name: LanzaJet
nav: Providers
network: true
overview: 'LanzaJet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Sustainable Aviation Fuel, Renewable Fuels, and Aviation.


  LanzaJet''s developer surface includes product news and 20 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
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
screenshot: https://apis.io/screenshots/lanzajet/lanzajet-2026-08-07T171459.png
security:
- kind: domain-security
  name: LanzaJet Domain Security
  slug: lanzajet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lanzajet
tags:
- Company
- Energy
- Sustainable Aviation Fuel
- Renewable Fuels
- Aviation
- Climate Tech
- Sustainability
- Biofuels
- Carbon Recycling
- Chemicals
website: https://www.lanzajet.com/
---
