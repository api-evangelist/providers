---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Private REST API backing the EarthOptics customer application (360 PRO dashboard) at app.earthoptics.com. Served from api.earthoptics.com on gunicorn behind Django REST Framework, with a drf-spectacul
  name: EarthOptics Platform API
  slug: earth-optics-platform-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/earth-optics/security/earth-optics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/earth-optics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/earth-optics/security/earth-optics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earth-optics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/earth-optics/authentication/earth-optics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/earth-optics-authentication.yml
- group: design
  href: https://artifacts.apis.io/earth-optics/conventions/earth-optics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/earth-optics-conventions.yml
- group: design
  href: https://artifacts.apis.io/earth-optics/errors/earth-optics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/earth-optics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/earth-optics/lifecycle/earth-optics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/earth-optics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/earth-optics/conformance/earth-optics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/earth-optics-conformance.yml
- group: build
  href: https://artifacts.apis.io/earth-optics/packages/earth-optics-packages.yml
  title: ''
  type: Packages
  url: packages/earth-optics-packages.yml
- group: agent
  href: https://artifacts.apis.io/earth-optics/well-known/earth-optics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/earth-optics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/earth-optics/well-known/earth-optics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/earth-optics-security.txt
- group: agent
  href: https://artifacts.apis.io/earth-optics/llms/earth-optics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/earth-optics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://earthoptics.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/earth-optics_stock/
- group: company
  title: ''
  type: Blog
  url: https://earthoptics.com/news-insights
- group: operate
  title: ''
  type: Support
  url: https://earthoptics.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EarthOptics
- group: start
  title: ''
  type: Login
  url: https://earthoptics.com/customer-login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://earthoptics.com/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://earthoptics.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/earthoptics/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/EarthOptics
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/EarthOptics
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/earthoptics/
- group: company
  title: ''
  type: Careers
  url: https://earthoptics.bamboohr.com/jobs/?source=bamboohr
- group: commercial
  href: https://artifacts.apis.io/earth-optics/terms/earth-optics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/earth-optics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/earth-optics/privacy/earth-optics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/earth-optics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/earth-optics/eligibility/earth-optics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/earth-optics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/earth-optics/ai-preferences/earth-optics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/earth-optics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/earth-optics/data-license/earth-optics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/earth-optics-data-license.yml
created: '2026-08-01'
description: EarthOptics is a soil data measurement and mapping company headquartered in Minneapolis, Minnesota. It combines proprietary in-field proximal sensing hardware, robotics, genomics and laboratory testing with machine learning models to produce high-resolution sub-field maps of soil compaction, fertility and nutrients, soil biology, moisture and soil organic carbon from far fewer physical samples than conventional soil testing. The company sells measurement and analytics, agronomic planning (crop planning, nutrient management, sub-field scripting) and carbon planning (carbon credit planning, sustainability-as-a-service, 45Z clean-fuel documentation) to farmers, agronomists and consultants, ranchers and landowners, seed suppliers, ag retail, carbon project developers and corporate sustainability teams. Results are delivered through the 360 PRO customer dashboard at app.earthoptics.com and through a dealer network. EarthOptics merged with soil-biology company Pattern Ag and reports
  having mapped more than five million acres. It operates a customer-facing web application backed by a private REST API, but publishes no public developer program, API documentation or SDKs.
image: https://s3.us-east-1.amazonaws.com/assets.earthoptics.com/user-photos/_1200x630_crop_center-center_82_none/seo-global.jpg
layout: provider
modified: '2026-08-01'
name: EarthOptics
nav: Providers
network: true
overview: 'EarthOptics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Soil, and Soil Data.


  EarthOptics'' developer surface includes authentication, engineering blog, support, and 26 more developer resources.'
random_paper: 35
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 12.1
      score: 24.0
      weight: 0.15
    base: 24.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.46
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 83.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/earth-optics/earth-optics-2026-08-07T164636.png
security:
- kind: authentication
  name: EarthOptics Authentication
  slug: earth-optics-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: EarthOptics Domain Security
  slug: earth-optics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EarthOptics Vulnerability Disclosure
  slug: earth-optics-vulnerability-disclosure
  summary_line: Hackerone · security.txt
slug: earth-optics
tags:
- Company
- Agriculture
- AgTech
- Soil
- Soil Data
- Precision Agriculture
- Soil Carbon
- Carbon
- Sustainability
- Agronomy
- Geospatial
- Remote Sensing
- Soil Health
- Carbon Credits
website: https://earthoptics.com/
---
