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
  url: https://conservationlabs.com/
- group: operate
  title: Knowledge Base
  type: Support
  url: https://conservationlabs.com/index.php/knowledge-base/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conservationlabs.com/index.php/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conservationlabs.com/privacy
- group: start
  title: Water Monitor App
  type: Login
  url: https://watermonitorapp.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conservation-labs
- group: auth
  href: https://artifacts.apis.io/conservation-labs/security/conservation-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conservation-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/conservation-labs/terms/conservation-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conservation-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conservation-labs/privacy/conservation-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conservation-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conservation-labs/eligibility/conservation-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conservation-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conservation-labs/ai-preferences/conservation-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conservation-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conservation-labs/data-license/conservation-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conservation-labs-data-license.yml
created: '2026-07-17'
description: Conservation Labs is a Pittsburgh-based smart water technology company, backed by Techstars, Amazon, RET Ventures and SustainVC. Its flagship product, H2know, is a clamp-on acoustic smart water monitor that measures a building's inbound pipe every second and uses patented sound-detection technology and machine learning to translate those signals into accurate water-flow estimates, leak alerts and water-usage insights delivered through a companion mobile and web app. The company also offers Sustainable Machines, an edge-to-cloud platform for machine condition monitoring and predictive maintenance. Conservation Labs serves residential homes, commercial real estate, restaurants and hotels, and industrial operators. As of this enrichment pass the company exposes a consumer-facing app but publishes no public developer API, OpenAPI specification, SDKs, or webhook documentation.
image: https://conservationlabs.com/wp-content/uploads/2020/03/CL-Logo-Horizontal-Dark-Text-website-300-x-51.png
layout: provider
modified: '2026-07-18'
name: Conservation Labs
nav: Providers
network: true
overview: 'Conservation Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water, IoT, Smart Home, and Sustainability.


  Conservation Labs'' developer surface includes support and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.91
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conservation-labs/conservation-labs-2026-07-25T210313.png
security:
- kind: domain-security
  name: Conservation Labs Domain Security
  slug: conservation-labs-domain-security
  summary_line: TLSv1.3
slug: conservation-labs
tags:
- Company
- Water
- IoT
- Smart Home
- Sustainability
- Leak Detection
- Sensors
- Predictive Maintenance
website: https://conservationlabs.com/
---
