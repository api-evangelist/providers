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
  href: https://artifacts.apis.io/play-versus/security/play-versus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/play-versus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playvs.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.playvs.com
- group: start
  title: ''
  type: Login
  url: https://app.playvs.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.playvs.com/signup
- group: operate
  title: ''
  type: Support
  url: https://help.playvs.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.playvs.com/en/
- group: company
  title: ''
  type: Blog
  url: https://playvs.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playvs.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playvs.com/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/playvs
- group: commercial
  href: https://artifacts.apis.io/play-versus/terms/play-versus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/play-versus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/play-versus/privacy/play-versus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/play-versus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/play-versus/eligibility/play-versus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/play-versus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/play-versus/ai-preferences/play-versus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/play-versus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/play-versus/data-license/play-versus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/play-versus-data-license.yml
created: '2026-07-17'
description: Play Versus (PlayVS) is North America's leading scholastic and collegiate esports platform, operating competitive gaming leagues for middle schools, high schools, and colleges alongside an esports curriculum and college recruitment services. The platform partners with major publishers including Riot Games, EA, Blizzard, and Psyonix, and runs its competitions and rosters through the app.playvs.com web application. PlayVS is a consumer/education product and does not publish a public developer API, developer portal, or API documentation surface; this profile captures its published identity, support, and policy properties. It was surfaced as a portfolio company of Battery Ventures and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/play-versus.png
layout: provider
modified: '2026-07-20'
name: Play Versus
nav: Providers
network: true
overview: 'Play Versus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Esports, Gaming, Education, and Scholastic.


  Play Versus'' developer surface includes signup flow, support, engineering blog, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.9
  coverage:
    artifact_dirs: 11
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
    operational_transparency: 4.8
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/play-versus/play-versus-2026-09-02T151440.png
security:
- kind: domain-security
  name: Play Versus Domain Security
  slug: play-versus-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: play-versus
tags:
- Company
- Esports
- Gaming
- Education
- Scholastic
- Competitions
- EdTech
website: https://playvs.com
---
