---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The CIA's FOIA Electronic Reading Room (CREST - CIA Records Search Tool) is a publicly searchable interface to declassified CIA records released under the Freedom of Information Act. The site provides
  name: CIA FOIA Electronic Reading Room (CREST)
  slug: cia-foia-reading-room
- description: The CIA World Factbook is the long-running unclassified almanac of reference information on 260 world entities including all sovereign countries, dependencies, and oceans, organized into the categorie
  name: CIA World Factbook (Country Profiles)
  slug: cia-world-factbook
- description: The CIA Museum digital collection is the public-facing online catalog of artifacts, exhibits, and stories from the CIA Museum, including historical espionage tools, declassified mission gear, and cura
  name: CIA Museum Digital Collection
  slug: cia-museum
- description: Studies in Intelligence is the CIA's professional journal published by the Center for the Study of Intelligence (CSI). The site provides unclassified articles, book reviews, and historical analyses on
  name: Studies in Intelligence Journal
  slug: cia-studies-in-intelligence
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/central-intelligence-agency/plans/central-intelligence-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/central-intelligence-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/central-intelligence-agency/rate-limits/central-intelligence-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/central-intelligence-agency-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/central-intelligence-agency/finops/central-intelligence-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/central-intelligence-agency-finops.yml
- group: auth
  href: https://artifacts.apis.io/central-intelligence-agency/security/central-intelligence-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/central-intelligence-agency-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/central-intelligence-agency
- group: company
  title: ''
  type: Website
  url: https://www.cia.gov/
- group: company
  title: ''
  type: About
  url: https://www.cia.gov/about/
- group: company
  title: ''
  type: News
  url: https://www.cia.gov/stories/
- group: other
  title: ''
  type: FOIA
  url: https://www.cia.gov/readingroom/
- group: other
  title: ''
  type: WorldFactbook
  url: https://www.cia.gov/the-world-factbook/
- group: other
  title: ''
  type: Museum
  url: https://www.cia.gov/legacy/museum/
- group: company
  title: ''
  type: Careers
  url: https://www.cia.gov/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.cia.gov/contact-cia/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cia.gov/privacy-statement/
- group: other
  title: ''
  type: NoFearAct
  url: https://www.cia.gov/no-fear-act/
- group: other
  title: ''
  type: AccessibilityStatement
  url: https://www.cia.gov/accessibility/
- group: other
  title: ''
  type: Tor
  url: http://ciadotgov4sjwlzihbbgxnqg3xiyrg7so2r2o3lt5wz5ypk4sxyjstad.onion/
- group: other
  title: ProgramAreas
  type: ProgramAreas
  url: ''
- group: other
  title: PublicResources
  type: PublicResources
  url: ''
created: '2024-12-03'
description: The Central Intelligence Agency (CIA) is the United States' civilian foreign intelligence service of the federal government, tasked with gathering, processing, and analyzing national security information from around the world. While the CIA does not maintain a formal public developer program, it publishes a small number of digital resources of interest to civic technologists and researchers, including the CIA.gov public website, the FOIA Electronic Reading Room (CREST) of declassified records, the World Factbook country profiles (open dataset, public domain), the CIA Museum digital collection, the Studies in Intelligence journal archive, and the agency's careers portal. Note that the World Factbook web product was discontinued on 4 February 2026, but a CC0-licensed JSON dataset of all 260 Factbook entities is preserved on GitHub by the community.
finops:
- has_sources: false
  method: generated
  name: Central Intelligence Agency Finops
  primary_unit: request
  service_category: API
  slug: central-intelligence-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/central-intelligence-agency.png
layout: provider
modified: '2026-07-25'
name: Central Intelligence Agency
nav: Providers
network: true
overview: 'Central Intelligence Agency is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, FOIA, Government, Intelligence, and National Security.


  Central Intelligence Agency''s developer surface includes product news and 16 more developer resources.'
plans:
- name: Central Intelligence Agency Plans Pricing
  plan_count: 3
  slug: central-intelligence-agency-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Central Intelligence Agency Rate Limits
  slug: central-intelligence-agency-rate-limits
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.16
      facet: regulatory
      mean: 13.3
      score: 5.6
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.1
  coverage:
    artifact_dirs: 6
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/central-intelligence-agency/central-intelligence-agency-2026-06-20T174128.png
security:
- kind: domain-security
  name: Central Intelligence Agency Domain Security
  slug: central-intelligence-agency-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: central-intelligence-agency
tags:
- Federal Government
- FOIA
- Government
- Intelligence
- National Security
- Open Data
- World Factbook
website: https://www.cia.gov/
---
