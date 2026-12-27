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
  url: https://www.mylaurelhealth.com/blog?format=rss
- group: company
  title: ''
  type: Website
  url: https://www.mylaurelhealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.mylaurelhealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.mylaurelhealth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mylaurelhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mylaurelhealth.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mylaurelhealth.com/
- group: auth
  href: https://artifacts.apis.io/mylaurel/security/mylaurel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mylaurel-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mylaurel/terms/mylaurel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mylaurel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mylaurel/privacy/mylaurel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mylaurel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mylaurel/eligibility/mylaurel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mylaurel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mylaurel/ai-preferences/mylaurel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mylaurel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mylaurel/data-license/mylaurel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mylaurel-data-license.yml
created: '2026-07-17'
description: myLaurel is a New York-based healthcare company delivering acute and transitional care in patients' homes. Its hybrid model pairs hands-on clinical teams with virtual technology support to prevent unnecessary hospitalizations, free critical hospital bed space, improve patient outcomes, and lower the total cost of care for both health systems and health plans. Reported results include a 49% reduction in 30-day readmissions, an average 1.5-day length-of-stay reduction, a 97 Net Promoter Score, and 3:1+ ROI within 90 days. myLaurel is a portfolio company of GV (Google Ventures). This profile has been enriched from the company's public web surface; it currently exposes no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mylaurel.png
layout: provider
modified: '2026-10-06'
name: myLaurel
nav: Providers
network: true
overview: 'myLaurel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Home Care, and Acute Care.


  myLaurel''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mylaurel/mylaurel-2026-08-07T184530.png
security:
- kind: domain-security
  name: myLaurel Domain Security
  slug: mylaurel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mylaurel
tags:
- Company
- Life Sciences
- Healthcare
- Home Care
- Acute Care
- Transitional Care
- Digital Health
- Value-Based Care
website: https://www.mylaurelhealth.com
---
