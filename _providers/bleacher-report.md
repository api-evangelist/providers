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
  url: https://feeds.bleacherreport.com/articles
- group: auth
  href: https://artifacts.apis.io/bleacher-report/security/bleacher-report-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bleacher-report-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bleacherreport.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bleacherreport
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bleacherreport.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wbdprivacy.com/policycenter/b2c
- group: commercial
  href: https://artifacts.apis.io/bleacher-report/terms/bleacher-report-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bleacher-report-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bleacher-report/eligibility/bleacher-report-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bleacher-report-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bleacher-report/data-license/bleacher-report-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bleacher-report-data-license.yml
created: '2026-07-17'
description: Bleacher Report is a digital sports media company headquartered in San Francisco and owned by Warner Bros. Discovery (Turner Sports). Founded in 2007, it delivers sports news, live scores, highlights, video, and community-driven commentary across the web and its iOS and Android applications, spanning the NFL, NBA, MLB, soccer, and other leagues. Bleacher Report maintains a public GitHub organization with open source engineering projects but does not publish a public developer API program; this profile was surfaced as a portfolio company of Uncork Capital and enriched into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bleacher-report.png
layout: provider
modified: '2026-10-06'
name: Bleacher Report
nav: Providers
network: true
overview: Bleacher Report is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Media, Sports News, and Content.
random_paper: 15
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bleacher-report/bleacher-report-2026-07-25T203312.png
security:
- kind: domain-security
  name: Bleacher Report Domain Security
  slug: bleacher-report-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bleacher-report
tags:
- Company
- Sports
- Media
- Sports News
- Content
- Entertainment
website: https://bleacherreport.com
---
