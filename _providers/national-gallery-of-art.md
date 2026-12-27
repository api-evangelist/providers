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
  type: BlogRSS
  url: https://www.nga.gov/rss.xml
- group: auth
  href: https://artifacts.apis.io/national-gallery-of-art/security/national-gallery-of-art-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-gallery-of-art-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-gallery-of-art
- group: company
  title: ''
  type: Website
  url: https://www.nga.gov/
- group: start
  title: ''
  type: Portal
  url: https://www.nga.gov/open-access-images.html
- group: other
  title: ''
  type: OpenData
  url: https://github.com/NationalGalleryOfArt/opendata
- group: other
  title: ''
  type: BulkData
  url: https://github.com/NationalGalleryOfArt/opendata/tree/main/data
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/publicdomain/zero/1.0/
- group: operate
  title: ''
  type: Contact
  url: https://www.nga.gov/contact.html
created: '2024-12-25'
description: The National Gallery of Art is a national art museum in Washington, D.C., located on the National Mall. The Gallery provides open access to images and data about its art collection through its Open Access program. While the Gallery does not publish a documented public REST API, it releases a comprehensive open dataset of more than 130,000 artworks and associated creators in CSV format under Creative Commons Zero licensing through its GitHub repository, with reconciled Wikidata Q-item identifiers for research interoperability.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-gallery-of-art.png
layout: provider
modified: '2026-10-06'
name: National Gallery of Art
nav: Providers
network: true
overview: 'National Gallery of Art is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Art, Federal Government, Museums, Open Data, and Cultural Heritage.


  National Gallery of Art''s developer surface includes developer portal and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.18
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-gallery-of-art/national-gallery-of-art-2026-06-20T190020.png
security:
- kind: domain-security
  name: National Gallery of Art Domain Security
  slug: national-gallery-of-art-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: national-gallery-of-art
tags:
- Art
- Federal Government
- Museums
- Open Data
- Cultural Heritage
website: https://www.nga.gov/
---
