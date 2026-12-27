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
  href: https://artifacts.apis.io/iterative-health/security/iterative-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iterative-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iterative.health
- group: operate
  title: ''
  type: Support
  url: https://iterative.health/contact-us-iterative-health/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iterative.health/terms-and-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iterative.health/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/iterative-health/terms/iterative-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iterative-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iterative-health/privacy/iterative-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iterative-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iterative-health/eligibility/iterative-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iterative-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/iterative-health/data-license/iterative-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iterative-health-data-license.yml
created: '2026-07-17'
description: Iterative Health is a Boston-based clinical research and healthcare technology company operating a global network of community-based clinical research sites that connect trial sponsors with providers to accelerate enrollment and expand patient access to investigational therapies. Its therapeutic focus spans gastroenterology, hepatology, obesity, and cardiology, and its SKOUT AI tooling (rooted in the company's computer-vision work in GI endoscopy) helps sites and sponsors run research more efficiently. Backed by GV and Obvious Ventures and funded through a $77M Series C, the company partners with provider networks including GI Alliance, One GI, and US Heart & Vascular. As of this enrichment pass Iterative Health publishes no public developer API, documentation, or developer portal; this profile captures its public company identity and domain-security posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iterative-health.png
layout: provider
modified: '2026-07-19'
name: Iterative Health
nav: Providers
network: true
overview: 'Iterative Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Clinical Research, Clinical Trials, and Gastroenterology.


  Iterative Health''s developer surface includes support and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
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
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iterative-health/iterative-health-2026-07-25T223001.png
security:
- kind: domain-security
  name: Iterative Health Domain Security
  slug: iterative-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: iterative-health
tags:
- Company
- Life Sciences
- Clinical Research
- Clinical Trials
- Gastroenterology
- Healthcare
- Artificial Intelligence
website: https://iterative.health
---
