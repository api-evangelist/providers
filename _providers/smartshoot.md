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
  href: https://artifacts.apis.io/smartshoot/security/smartshoot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartshoot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartshoot.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.smartshoot.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.smartshoot.com
- group: operate
  title: ''
  type: Support
  url: https://www.smartshoot.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartshoot.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartshoot.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartshoot
- group: commercial
  href: https://artifacts.apis.io/smartshoot/terms/smartshoot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartshoot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartshoot/privacy/smartshoot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smartshoot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smartshoot/eligibility/smartshoot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartshoot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smartshoot/ai-preferences/smartshoot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smartshoot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smartshoot/data-license/smartshoot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartshoot-data-license.yml
created: '2026-07-17'
description: SmartShoot is a San Francisco-based (founded 2012) photography and video production platform that connects enterprises and marketing teams with a managed network of more than 200,000 professional photographers and videographers to produce custom, on-brand photo and video content at scale. The web-based platform coordinates shoot booking, project collaboration, editing, and cloud-based delivery across many locations, serving e-commerce, real estate, and multi-location brands such as Google, YouTube, Uber, Expedia, and Yelp. SmartShoot is a B2B managed-service marketplace with no publicly documented developer API, OpenAPI/AsyncAPI specification, SDK, MCP server, or developer portal as of this enrichment pass; it was surfaced as a portfolio company of Uncork Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartshoot.png
layout: provider
modified: '2026-07-21'
name: SmartShoot
nav: Providers
network: true
overview: 'SmartShoot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photography, Video Production, Creative Services, and Marketplace.


  SmartShoot''s developer surface includes signup flow, support, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.62
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.6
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
screenshot: https://apis.io/screenshots/smartshoot/smartshoot-2026-09-02T155935.png
security:
- kind: domain-security
  name: SmartShoot Domain Security
  slug: smartshoot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartshoot
tags:
- Company
- Photography
- Video Production
- Creative Services
- Marketplace
- Content Production
- Enterprise
website: https://www.smartshoot.com/
---
