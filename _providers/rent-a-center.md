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
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/rent-a-center/security/rent-a-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rent-a-center-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rentacenter
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rent-a-center
- group: company
  title: Rent-A-Center
  type: Website
  url: https://www.rentacenter.com
- group: company
  title: Acima
  type: Website
  url: https://www.acima.com
- group: start
  title: Rent-A-Center ePay
  type: Portal
  url: https://epay.rentacenter.com
- group: other
  title: Rent-A-Center Android App
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.rac.racmobile
- group: operate
  title: Rent-A-Center Customer Service
  type: Support
  url: https://www.rentacenter.com/en/customer-service
- group: company
  title: Upbound Group
  type: Website
  url: https://www.upbound.com
- group: company
  title: Rent-A-Center Blog
  type: Blog
  url: https://www.rentacenter.com/en/blog
- group: docs
  href: https://artifacts.apis.io/rent-a-center/json-schema/rent-a-center-lease-agreement-schema.json
  title: Rent-A-Center Lease Agreement Schema
  type: JSONSchema
  url: json-schema/rent-a-center-lease-agreement-schema.json
- group: design
  href: https://artifacts.apis.io/rent-a-center/json-structure/rent-a-center-lease-structure.json
  title: Rent-A-Center Lease Structure
  type: JSONStructure
  url: json-structure/rent-a-center-lease-structure.json
- group: design
  href: https://artifacts.apis.io/rent-a-center/json-ld/rent-a-center-context.jsonld
  title: Rent-A-Center JSON-LD Context
  type: JSONLD
  url: json-ld/rent-a-center-context.jsonld
- group: design
  href: https://artifacts.apis.io/rent-a-center/vocabulary/rent-a-center-vocabulary.yml
  title: Rent-A-Center Vocabulary
  type: Vocabulary
  url: vocabulary/rent-a-center-vocabulary.yml
created: '2026-03-24'
description: Rent-A-Center is a lease-to-own retail company providing furniture, electronics, appliances, and computers through its Rent-A-Center stores and Acima (formerly AcceptanceNOW) in-store kiosk program. Headquartered in Plano, Texas, Rent-A-Center operates thousands of stores across the United States, Mexico, and Puerto Rico. The company's technology platform supports online store management, customer account self-service, lease agreement processing, and the Preferred Lease virtual store integration program for retail partners. No public developer API is currently documented. The Acima platform provides a lease-to-own integration capability for partner retailers via a separate developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rent-a-center.png
json_schemas:
- name: Rent-A-Center Lease Agreement
  property_count: 15
  slug: rent-a-center-lease-agreement
json_structures:
- name: Rent-A-Center Lease Structure
  property_count: 0
  slug: rent-a-center-lease-structure
jsonld:
- class_count: 14
  name: Rent A Center Context
  property_count: 11
  slug: rent-a-center-context
layout: provider
modified: '2026-05-02'
name: Rent-A-Center
nav: Providers
network: true
overview: 'Rent-A-Center is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Lease-to-Own, Consumer Finance, Electronics, and Furniture.


  The Rent-A-Center catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rent-A-Center''s developer surface includes developer portal, support, engineering blog, and 11 more developer resources.'
press:
- date: ''
  title: Press Releases
  url: https://www.wiley.law/insights-pressreleases?page=140&do_item_search=1&sp_login_wiley=dd45f00bfe94f00a1c3a98e81440f019-live11&type=4
- date: ''
  title: West Elm Teams up with Rent the Runway for Home Decor ...
  url: https://www.aarete.com/insights/west-elm-teams-up-with-rent-the-runway-for-home-decor-rental/
- date: ''
  title: Rent-A-Center Announces National Rent-to-Own Program ...
  url: https://www.prnewswire.com/news-releases/rent-a-center-announces-national-rent-to-own-program-launch-rac-exchange-302086525.html
- date: ''
  title: 'Virtual rent-to-own agreements: A fintech disruption'
  url: https://www.hausfeld.com/what-we-think/competition-bulletin/virtual-rent-to-own-agreements-a-fintech-disruption
- date: ''
  title: Rent-A-Center Acquires Acima For Lease-To-Own
  url: https://www.pymnts.com/news/partnerships-acquisitions/2020/rent-a-center-acquires-acima-for-virtual-lease-to-own-platform/
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rent-A-Center — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rent-a-center-jsonschema-spectral-rules
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.81
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 23.5
    contract_quality: 17.5
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rent-a-center/rent-a-center-2026-06-20T192849.png
security:
- kind: domain-security
  name: Rent-A-Center Domain Security
  slug: rent-a-center-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rent-a-center
tags:
- Retail
- Lease-to-Own
- Consumer Finance
- Electronics
- Furniture
- Fortune 1000
website: https://www.rentacenter.com
---
