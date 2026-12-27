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
  url: https://guild.com/
- group: company
  title: ''
  type: About
  url: https://guild.com/about
- group: company
  title: ''
  type: Blog
  url: https://guild.com/insights
- group: company
  title: ''
  type: Careers
  url: https://guild.com/careers
- group: start
  title: ''
  type: Login
  url: https://www.guildeducation.com/
- group: commercial
  title: ''
  type: Legal
  url: https://guild.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guild.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guild.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/guild/security/guild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guild-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.guild.com
- group: company
  title: ''
  type: Blog
  url: https://guild.com/blog
- group: commercial
  href: https://artifacts.apis.io/guild/terms/guild-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/guild-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/guild/privacy/guild-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/guild-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/guild/eligibility/guild-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/guild-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/guild/ai-preferences/guild-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/guild-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/guild/data-license/guild-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/guild-data-license.yml
created: '2026-07-17'
description: Guild (formerly Guild Education) is an education benefits and career opportunity platform that partners with large employers to fund and administer workforce education, upskilling, and career-mobility programs for their frontline and hourly employees. Employers offer Guild as a benefit; employees access a curated marketplace of degrees, certificates, bootcamps, English-language, and professional-skilling programs from vetted learning providers, plus coaching and career navigation to move into higher-demand roles. Guild is a B2B/B2B2C SaaS platform sold to enterprise HR and talent-development teams to fill critical roles, improve retention, increase internal mobility, and prove measurable ROI. Founded in 2015 and headquartered in Denver, Colorado, Guild is a venture-backed company. This profile was surfaced from investor portfolios and enriched by the API Evangelist pipeline; Guild publishes no public developer API, SDKs, or developer documentation at this time.
image: https://a-us.storyblok.com/f/1022650/1500x989/38d025187e/guild-supports-your-employees.jpg
layout: provider
modified: '2026-07-19'
name: Guild
nav: Providers
network: true
overview: 'Guild is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Education, Workforce Development, and Employee Benefits.


  Guild''s developer surface includes engineering blog, legal docs, and 14 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.65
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guild/guild-2026-07-25T220427.png
security:
- kind: domain-security
  name: Guild Domain Security
  slug: guild-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guild
tags:
- Company
- Cloud
- Education
- Workforce Development
- Employee Benefits
- Upskilling
- Career Mobility
- Learning and Development
- Human Resources
- Software-as-a-Service
website: https://guild.com/
---
