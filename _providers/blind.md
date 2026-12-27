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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.teamblind.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.teamblind.com/news/feed.xml
- group: auth
  href: https://artifacts.apis.io/blind/security/blind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teamblind.com/
- group: operate
  title: ''
  type: Support
  url: https://help.teamblind.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.teamblind.com/setting/term
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.teamblind.com/setting/privacy
- group: commercial
  href: https://artifacts.apis.io/blind/terms/blind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blind/privacy/blind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blind/eligibility/blind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blind/ai-preferences/blind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blind/data-license/blind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blind-data-license.yml
created: '2026-07-17'
description: 'Blind (teamblind.com) is an anonymous professional community platform where verified employees discuss compensation, interview experiences, layoffs, company culture, and career decisions while preserving their anonymity through work-email verification. The platform organizes conversation into company channels, industry topics, and location-based feeds, and runs on a freemium model with a For Business offering. It operates primarily as a consumer mobile and web app; no public developer API, developer portal, or well-known discovery surface was found during enrichment (all /.well-known/* probes returned 404). Sector: consumer / professional social network. Surfaced as a portfolio company of dcm-ventures.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blind.png
layout: provider
modified: '2026-10-06'
name: Blind
nav: Providers
network: true
overview: 'Blind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Social Network, Professional Network, and Community.


  Blind''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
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
screenshot: https://apis.io/screenshots/blind/blind-2026-07-25T203316.png
security:
- kind: domain-security
  name: Blind Domain Security
  slug: blind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blind
tags:
- Company
- Consumer
- Social Network
- Professional Network
- Community
- Anonymous
- Careers
- Workplace
website: https://www.teamblind.com/
---
