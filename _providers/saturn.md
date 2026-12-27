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
  type: Website
  url: https://www.joinsaturn.com/
- group: company
  title: ''
  type: Blog
  url: https://www.joinsaturn.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.joinsaturn.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinsaturn.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinsaturn.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/saturn/security/saturn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saturn-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/saturn/terms/saturn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/saturn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/saturn/privacy/saturn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/saturn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/saturn/eligibility/saturn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/saturn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/saturn/ai-preferences/saturn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/saturn-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/saturn/data-license/saturn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/saturn-data-license.yml
created: '2026-07-17'
description: Saturn is a mobile calendar and scheduling app built for high school students, designed around the complexities of the school day, built around your friends, and kept truly real-time. Students import their class schedule, see what their friends are doing, coordinate activities, and share their calendar socially. The company positions itself as "the next generation calendar, enabling time together for all." Saturn is a consumer iOS and Android application distributed through the App Store and Google Play; it exposes no public developer API, SDK, or documentation surface. Backed by General Catalyst and Insight Partners, with notable individual investors including Jeff Bezos, Marc Benioff, and Dara Khosrowshahi.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saturn.png
layout: provider
modified: '2026-07-21'
name: Saturn
nav: Providers
network: true
overview: 'Saturn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Calendar, Scheduling, Consumer, and Mobile.


  Saturn''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saturn/saturn-2026-09-02T154430.png
security:
- kind: domain-security
  name: Saturn Domain Security
  slug: saturn-domain-security
  summary_line: TLSv1.3 · HSTS
slug: saturn
tags:
- Company
- Calendar
- Scheduling
- Consumer
- Mobile
- Social
- Education
- Productivity
website: https://www.joinsaturn.com/
---
