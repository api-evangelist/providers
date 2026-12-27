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
  url: https://www.maxdrive.ai/
- group: company
  title: ''
  type: Blog
  url: https://max-drive.medium.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maxdrive.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maxdrive.ai/max-privacy-data-protection-policy
- group: operate
  title: ''
  type: Support
  url: https://www.maxdrive.ai/contact-us
- group: auth
  href: https://artifacts.apis.io/metro-africa-xpress/security/metro-africa-xpress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metro-africa-xpress-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/metro-africa-xpress/terms/metro-africa-xpress-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metro-africa-xpress-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metro-africa-xpress/privacy/metro-africa-xpress-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metro-africa-xpress-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metro-africa-xpress/eligibility/metro-africa-xpress-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/metro-africa-xpress-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/metro-africa-xpress/data-license/metro-africa-xpress-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/metro-africa-xpress-data-license.yml
created: '2026-07-17'
description: Metro Africa Xpress (MAX), operating as maxdrive.ai, is a Nigerian technology-driven mobility company on a mission to make transportation safe, affordable, accessible and sustainable across Africa. MAX finances and deploys vehicles — including electric two- and three-wheelers — to a vetted network of driver-partners ("champions"), and runs a drivers services platform, electric-vehicle assembly and charging infrastructure, enterprise last-mile logistics, and mobility gov-tech solutions. Emerging from the MIT and Techstars ecosystem, MAX is backed by Novastar Ventures, Goodwell, Shell Foundation, Breakthrough Energy, Capria and Yamaha, and operates across Nigeria, Cameroon and other West African markets. The company publishes a marketing and corporate website only; no public developer program, API, or developer portal was found during enrichment.
image: https://cdn.prod.website-files.com/603cefb03824d30d3a83dad0/60d0260271570ae4592aa5df_Web_clip.png
layout: provider
modified: '2026-07-20'
name: Metro Africa Xpress
nav: Providers
network: true
overview: 'Metro Africa Xpress is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Transportation, Electric Vehicles, and Vehicle Financing.


  Metro Africa Xpress'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metro-africa-xpress/metro-africa-xpress-2026-08-07T172745.png
security:
- kind: domain-security
  name: Metro Africa Xpress Domain Security
  slug: metro-africa-xpress-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metro-africa-xpress
tags:
- Company
- Mobility
- Transportation
- Electric Vehicles
- Vehicle Financing
- Logistics
- Fintech
- Africa
- Nigeria
website: https://www.maxdrive.ai/
---
