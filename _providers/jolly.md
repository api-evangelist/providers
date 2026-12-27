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
  band: agent-aware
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://jolly.com/blog
- group: company
  title: ''
  type: Website
  url: https://jolly.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jolly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jolly.com/privacy
- group: start
  title: ''
  type: Login
  url: https://admin.joinperry.app/
- group: operate
  title: ''
  type: Support
  url: mailto:hey@jolly.com
- group: auth
  href: https://artifacts.apis.io/jolly/security/jolly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jolly-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/jolly/terms/jolly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jolly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jolly/privacy/jolly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jolly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jolly/eligibility/jolly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jolly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jolly/ai-preferences/jolly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jolly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jolly/data-license/jolly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jolly-data-license.yml
created: '2026-07-17'
description: Jolly is an AI-powered workforce engagement platform that uses a points-based rewards system, gamification, and performance-based incentives to drive engagement, utilization, compliance, and recruitment for frontline and part-time workforces. Employees earn points by completing work-related missions (taking shifts, arriving on time, hitting productivity goals) and redeem them for real-world rewards from partners such as Walmart, Amazon, and Visa. Employers use an AI campaign builder, programmatic employee referrals, an internal social recognition platform, real-time analytics (flight-risk detection, employee NPS, engagement metrics via ERP/EMR integrations), and white-label branding. Jolly serves healthcare, logistics, manufacturing, staffing, farming, retail, warehousing, construction, and military employers. Based at Cornell Tech in New York City, the company raised a $16.5M Series A and is backed by Bullpen Capital along with executives from Tesla, Coinbase, Stripe, PayPal,
  and Discord. Jolly does not currently publish a public developer API, SDKs, or documentation surface; this profile captures its public identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jolly.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.jolly.com over HTTP.
  name: Jolly MCP Server
  slug: jolly
modified: '2026-10-06'
name: Jolly
nav: Providers
network: true
overview: 'Jolly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce Engagement, Employee Rewards, Gamification, and Human Resources.


  Jolly''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jolly/jolly-2026-07-25T223230.png
security:
- kind: domain-security
  name: Jolly Domain Security
  slug: jolly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jolly
tags:
- Company
- Workforce Engagement
- Employee Rewards
- Gamification
- Human Resources
- Frontline Workforce
- Workforce Management
- Recruiting
- Incentives
- Loyalty & Incentives
website: https://jolly.com
---
