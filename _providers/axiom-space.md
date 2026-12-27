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
  type: Website
  url: https://www.axiomspace.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Axiom-Space
- group: company
  title: ''
  type: Blog
  url: https://www.axiomspace.com/newsroom
- group: company
  title: ''
  type: Newsroom
  url: https://www.axiomspace.com/newsroom
- group: operate
  title: ''
  type: PressReleases
  url: https://www.axiomspace.com/archive/releases
- group: company
  title: ''
  type: Newsletter
  url: https://www.axiomspace.com/connect
- group: company
  title: ''
  type: Careers
  url: https://www.axiomspace.com/careers
- group: company
  title: ''
  type: Partners
  url: https://www.axiomspace.com/partners
- group: other
  title: ''
  type: Team
  url: https://www.axiomspace.com/team
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.axiomspace.com/compliance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.axiomspace.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.axiomspace.com/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.axiomspace.com/acceptable-use-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.axiomspace.com/cookie-policy
- group: auth
  href: https://artifacts.apis.io/axiom-space/security/axiom-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axiom-space-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/axiom-space/llms/axiom-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axiom-space-llms.txt
- group: commercial
  href: https://artifacts.apis.io/axiom-space/terms/axiom-space-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axiom-space-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axiom-space/privacy/axiom-space-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axiom-space-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/axiom-space/eligibility/axiom-space-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axiom-space-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/axiom-space/ai-preferences/axiom-space-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/axiom-space-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/axiom-space/data-license/axiom-space-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/axiom-space-data-license.yml
created: '2026-07-31'
description: Axiom Space, Inc. is a privately funded American space infrastructure developer headquartered in Houston, Texas, founded in 2016 by Kam Ghaffarian and former NASA International Space Station Program Manager Michael Suffredini. The company is building Axiom Station, the world's first commercial space station and planned successor to the ISS, and has flown private astronaut missions to the ISS (Ax-1 through Ax-4). Axiom Space also develops the Axiom Extravehicular Mobility Unit (AxEMU) spacesuit for NASA's return to the lunar surface, and sells human spaceflight, microgravity research, in-space manufacturing, and Orbital Data Center services (in-orbit cloud compute, with the ODC T1 node built alongside Kepler Communications and Skyloom Global). As of this enrichment pass Axiom Space publishes no public developer API, SDK, developer portal, or machine-readable API contract — every offering is transacted through direct enterprise, agency, and government engagement, and its only
  public code presence is a two-repository GitHub organization holding forks of NASA simulation software (Trick and GUNNS).
image: https://cdn.prod.website-files.com/671fb31e0ed79c76c93e0fee/6761f94d1b74000fa9879891_61d17a8731355047a7541bab06bd8c50_AxStation_OpenGraph.webp
layout: provider
modified: '2026-07-31'
name: Axiom Space
nav: Providers
network: true
overview: 'Axiom Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Commercial Spaceflight, and Space Station.


  Axiom Space''s developer surface includes engineering blog, legal docs, and 19 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 13.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 15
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
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axiom-space/axiom-space-2026-08-07T162039.png
security:
- kind: domain-security
  name: Axiom Space Domain Security
  slug: axiom-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: axiom-space
tags:
- Company
- Aerospace
- Space
- Commercial Spaceflight
- Space Station
- Human Spaceflight
- Microgravity Research
- In-Space Manufacturing
- Spacesuits
- Orbital Data Center
- Edge Computing
- Government Contractor
website: https://www.axiomspace.com/
---
