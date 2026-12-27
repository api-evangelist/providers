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
api_count: 1
apis:
- description: UK official public record API
  name: Gazette Data, UK
  slug: gazette-data-uk
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thegazette.co.uk/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.thegazette.co.uk/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thegazette.co.uk/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thegazette.co.uk/place-notice/pricing
- group: start
  title: ''
  type: Login
  url: https://www.thegazette.co.uk/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheGazette
- group: auth
  href: https://artifacts.apis.io/gazette-data-uk/security/gazette-data-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gazette-data-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thegazette.co.uk/data
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://www.thegazette.co.uk/rss.xml
created: '2026-05-28'
description: UK official public record API
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gazette-data-uk.png
layout: provider
modified: '2026-05-28'
name: Gazette Data, UK
nav: Providers
network: true
overview: 'Gazette Data, UK is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government and Public APIs.


  Gazette Data, UK''s developer surface includes support, pricing, engineering blog, and 7 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 15.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.5
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gazette-data-uk/gazette-data-uk-2026-06-20T181654.png
security:
- kind: domain-security
  name: Gazette Data, UK Domain Security
  slug: gazette-data-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gazette-data-uk
tags:
- Government
- Public APIs
website: https://www.thegazette.co.uk/data
---
