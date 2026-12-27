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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/zipcar-com/security/zipcar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zipcar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zipcar.com
- group: other
  title: ''
  type: HowItWorks
  url: https://www.zipcar.com/how
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zipcar.com/pricing
- group: other
  title: ''
  type: Cities
  url: https://www.zipcar.com/cities
- group: other
  title: ''
  type: Business
  url: https://www.zipcar.com/business
- group: other
  title: ''
  type: Universities
  url: https://www.zipcar.com/universities
- group: start
  title: ''
  type: MemberPortal
  url: https://my.zipcar.com
- group: operate
  title: ''
  type: Support
  url: https://support.zipcar.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://owa.zipcar.com
- group: docs
  title: ''
  type: Documentation
  url: https://owa.zipcar.com/documentation
- group: other
  title: ''
  type: APICatalog
  url: https://owa.zipcar.com/api-catalog
- group: company
  title: ''
  type: PartnerAPIBaseURL
  url: https://api.zipcar.com/partner-api
- group: operate
  title: ''
  type: DeveloperContact
  url: mailto:developerportal@zipcar.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Zipcar
- group: company
  title: ''
  type: Blog
  url: https://www.zipcar.com/ziptopia
- group: company
  title: ''
  type: Press
  url: https://www.zipcar.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.zipcar.com/careers
- group: other
  title: ''
  type: ParentCompany
  url: https://www.avisbudgetgroup.com
- group: company
  title: ''
  type: ParentInvestorRelations
  url: https://ir.avisbudgetgroup.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Zipcar
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/zipcar
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/zipcar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zipcar
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/Zipcar
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Zipcar
created: '2026-05-25'
description: 'Zipcar is a Boston, Massachusetts-based car sharing service operating in more than 500 cities across North America and Europe, including major US metros (Boston, Chicago, Los Angeles, New York, Philadelphia, Portland, San Francisco, Seattle, Washington DC) and Canadian cities (Toronto, Hamilton, the Golden Horseshoe). Members reserve vehicles by the hour or day through the Zipcar mobile app, unlock cars with their phone, and pay per usage with gas, EV charging, standard damage protection insurance, and professional maintenance included. Zipcar serves consumer members, universities (Zipcar for Universities), and businesses (Zipcar for Business) with weekday fleet programs. Zipcar is a wholly-owned subsidiary of Avis Budget Group, Inc. (NASDAQ: CAR), which acquired the company in March 2013 for approximately $500 million. Zipcar exposes a REST-based Partner API at api.zipcar.com/partner-api, documented at owa.zipcar.com/documentation, that returns JSON for Location List and Location
  Detail resources (vehicles available at a lat/long); access is gated and granted on request via developerportal@zipcar.com — there is no public OpenAPI spec, SDK, or self-service developer signup. Zipcar also operates a public GitHub organization (github.com/Zipcar) hosting internal DevOps tooling (Concourse resources, Ansible helpers, BOSH helpers, monitoring agents) rather than client-facing API artifacts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zipcar-com.png
layout: provider
modified: '2026-05-25'
name: Zipcar
nav: Providers
network: true
overview: 'Zipcar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Car Sharing, Mobility, Transportation, Vehicle Rental, and Fleet Management.


  Zipcar''s developer surface includes pricing, support, documentation, GitHub presence, engineering blog, YouTube channel, and 20 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zipcar-com/zipcar-com-2026-06-20T201916.png
security:
- kind: domain-security
  name: Zipcar Domain Security
  slug: zipcar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zipcar-com
tags:
- Car Sharing
- Mobility
- Transportation
- Vehicle Rental
- Fleet Management
- Urban Mobility
- Shared Mobility
- Partner API
- Location
- Avis Budget Group
website: https://www.zipcar.com
---
