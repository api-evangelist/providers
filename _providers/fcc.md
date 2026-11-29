---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-11-28'
api_count: 6
apis:
- description: Provides information about FCC-issued licenses for use of the nation's airwaves, including snapshots of license counts across different radio services such as 700 MHz, 800 MHz Cellular, AWS, PCS, BRS,
  name: FCC License View API
  slug: license-view
- description: Returns a high-level overview of spectrum ownership across the United States within the 225 MHz to 3700 MHz frequency range, including call sign, licensee name, common name, radio service code, and ma
  name: FCC Spectrum Dashboard API
  slug: spectrum-dashboard
- description: Enables external users and organizations to search the FCC Electronic Comment Filing System (ECFS) for regulatory filings and public comments without using the web interface. Free API key registration
  name: FCC Electronic Comment Filing System (ECFS) API
  slug: ecfs
- description: Provides access to consumer complaint data submitted to the FCC, including complaints about telephone, internet, television, and radio services.
  name: FCC Consumer Complaints Center Data API
  slug: consumer-complaints
- description: Provides programmatic access to public inspection files for broadcast, cable, satellite, and wireless telecommunications entities regulated by the FCC.
  name: FCC Public Inspection Files API
  slug: public-inspection-files
- description: Allows ISPs and developers to interface with the FCC Broadband Data Collection system via API endpoints, including the ability to respond to fixed availability challenges programmatically.
  name: FCC Broadband Data Collection (BDC) API
  slug: broadband-data-collection
- description: Makes FCC website content accessible to applications, leveraging Drupal as a content management system to deliver news, documents, and regulatory content programmatically.
  name: FCC Content API
  slug: content
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Get AM antenna pattern data
  name: FCC (Federal Communications Commission) Am Pattern API
  slug: fcc-am-pattern-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Get antenna pattern data for TV and FM stations
  name: FCC (Federal Communications Commission) Antenna API
  slug: fcc-antenna-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Get market area data by latitude and longitude
  name: FCC (Federal Communications Commission) Area API
  slug: fcc-area-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Get census block, county, and state FIPS codes by latitude and longitude
  name: FCC (Federal Communications Commission) Block API
  slug: fcc-block-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Convert between decimal degrees and degrees-minutes-seconds
  name: FCC (Federal Communications Commission) Coordinate Conversion API
  slug: fcc-coordinate-conversion-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Get service contour for TV and FM stations
  name: FCC (Federal Communications Commission) Coverage API
  slug: fcc-coverage-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Calculate distance using F-curve propagation curves
  name: FCC (Federal Communications Commission) Distance API
  slug: fcc-distance-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Get terrain elevation data at a given location
  name: FCC (Federal Communications Commission) Elevation API
  slug: fcc-elevation-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Get coverage contour by entity (call sign, facility ID, or application ID)
  name: FCC (Federal Communications Commission) Entity API
  slug: fcc-entity-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Get Height Above Average Terrain (HAAT) data
  name: FCC (Federal Communications Commission) Haat API
  slug: fcc-haat-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Get terrain elevation profile between two points
  name: FCC (Federal Communications Commission) Profile API
  slug: fcc-profile-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Project coordinates between coordinate reference systems
  name: FCC (Federal Communications Commission) Projection API
  slug: fcc-projection-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  conformant_ops: 1
  description: Dataset catalog and resources
  name: FCC (Federal Communications Commission) Datasets API
  slug: fcc-datasets-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: The Filings API from FCC (Federal Communications Commission) — 1 operation(s) for filings.
  name: FCC (Federal Communications Commission) Filings API
  slug: fcc-filings-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: Pirate Radio Broadcasting Database
  name: FCC (Federal Communications Commission) Pirate Radio API
  slug: fcc-pirate-radio-api
- baseURL: https://data.fcc.gov/api/license-view
  baseurl_source: declared
  description: The Proceedings API from FCC (Federal Communications Commission) — 1 operation(s) for proceedings.
  name: FCC (Federal Communications Commission) Proceedings API
  slug: fcc-proceedings-api
artifact_total: 40
collections:
- collection_type: open
  name: FCC Contours Am Pattern API
  slug: open-fcc-am-pattern-api
- collection_type: open
  name: FCC Contours Antenna API
  slug: open-fcc-antenna-api
- collection_type: open
  name: FCC and Census Block Area API
  slug: open-fcc-area-api
- collection_type: open
  name: FCC Area and Census Block API
  slug: open-fcc-block-api
- collection_type: open
  name: FCC Contours Coordinate Conversion API
  slug: open-fcc-coordinate-conversion-api
- collection_type: open
  name: FCC Contours Coverage API
  slug: open-fcc-coverage-api
- collection_type: open
  name: FCC Contours Distance API
  slug: open-fcc-distance-api
- collection_type: open
  name: FCC Contours Elevation API
  slug: open-fcc-elevation-api
- collection_type: open
  name: FCC Contours Entity API
  slug: open-fcc-entity-api
- collection_type: open
  name: FCC Contours Haat API
  slug: open-fcc-haat-api
- collection_type: open
  name: FCC Contours Profile API
  slug: open-fcc-profile-api
- collection_type: open
  name: FCC Contours Projection API
  slug: open-fcc-projection-api
common:
- group: other
  href: https://artifacts.apis.io/fcc/capabilities/fcc-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fcc-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/FCC/bdcapi/issues
- group: auth
  href: https://artifacts.apis.io/fcc/security/fcc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fcc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fcc.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.fcc.gov/reports-research/developers
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/FCC
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/federal-communications-commission
- group: company
  title: ''
  type: Blog
  url: https://www.fcc.gov/news-events
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fcc.gov/reports-research/developers/api-terms-service
- group: operate
  title: ''
  type: StatusPage
  url: https://www.fcc.gov
- group: other
  title: ''
  type: X
  url: https://x.com/FCC
- group: commercial
  href: https://artifacts.apis.io/fcc/plans/fcc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fcc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fcc/rate-limits/fcc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fcc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fcc/finops/fcc-finops.yml
  title: ''
  type: FinOps
  url: finops/fcc-finops.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fcc.gov/reports-research/developers/api-terms-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fcc
created: '2026-06-13'
description: The Federal Communications Commission provides free public REST APIs for radio station license lookup, broadband coverage maps, spectrum auction data, broadcast contours, census block conversions, consumer complaint databases, electronic comment filings, and regulatory data. All APIs are free with no authentication required for most endpoints.
finops:
- has_sources: false
  method: generated
  name: FCC (Federal Communications Commission) Finops
  primary_unit: ''
  service_category: ''
  slug: fcc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fcc.png
layout: provider
modified: '2026-06-13'
name: FCC (Federal Communications Commission)
nav: Providers
network: true
overview: 'FCC (Federal Communications Commission) publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Am Pattern API, Antenna API, Area API, and 20 more. Tagged areas include Federal Government, Telecommunications, Radio, Broadband, and Spectrum.


  The FCC (Federal Communications Commission) catalog on APIs.io includes 1 Spectral governance ruleset.


  FCC (Federal Communications Commission)''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: FCC (Federal Communications Commission) Plans Pricing
  plan_count: 1
  slug: fcc-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: FCC (Federal Communications Commission) Rate Limits
  slug: fcc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: FCC (Federal Communications Commission) API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 5
    warn: 1
  slug: fcc-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.56
      facet: regulatory
      mean: 20.4
      score: 3.3
      weight: 0.15
    base: 31.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.99
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 11.9
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.0
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 3.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fcc/fcc-2026-06-20T181103.png
security:
- kind: domain-security
  name: FCC (Federal Communications Commission) Domain Security
  slug: fcc-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fcc
tags:
- Federal Government
- Telecommunications
- Radio
- Broadband
- Spectrum
- Licensing
- Regulatory
website: https://www.fcc.gov
---
