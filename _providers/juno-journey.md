---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/juno-journey/security/juno-journey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juno-journey-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/juno-journey/plans/juno-journey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/juno-journey-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.junojourney.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.junojourney.com/pricing
- group: start
  title: ''
  type: Login
  url: https://auth.junojourney.com/auth/login
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.junojourney.com/knowledge-hub
- group: company
  title: ''
  type: Blog
  url: https://www.junojourney.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.junojourney.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.junojourney.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.junojourney.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.junojourney.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.junojourney.com/
- group: auth
  href: https://artifacts.apis.io/juno-journey/security/juno-journey-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/juno-journey-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/juno-journey/terms/juno-journey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/juno-journey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/juno-journey/privacy/juno-journey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/juno-journey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/juno-journey/eligibility/juno-journey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/juno-journey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/juno-journey/ai-preferences/juno-journey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/juno-journey-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/juno-journey/data-license/juno-journey-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/juno-journey-data-license.yml
created: '2026-07-17'
description: Juno Journey is an AI-powered Learning & Development (L&D) platform that unifies employee training, personalized development planning, skills analytics, and performance management into a single "HumAIn Workforce Platform." Its Juno Agents automate course authoring, build adaptive personal development plans, deliver real-time in-context knowledge assistance, and surface live capability analytics, while a built-in LMS aggregates 150+ external content providers. The product connects to HRIS, identity, messaging, calendar, and performance systems through pre-built integrations (Slack, Okta, Workday, BambooHR, HiBob, Personio, Cornerstone, Google Drive, Microsoft Azure). Juno Journey is a portfolio company of Insight Partners. As of this profile it publishes a marketing site, pricing, a knowledge hub, a blog, a status page, and a public trust center (ISO/IEC 27001, GDPR, CCPA) but exposes no public developer API, OpenAPI, or developer portal.
image: https://assets.junojourney.com/commercial-site/images/favicon.png
layout: provider
modified: '2026-07-19'
name: Juno Journey
nav: Providers
network: true
overview: 'Juno Journey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Learning and Development, LMS, Human Resources, and Employee Training.


  Juno Journey''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Juno Journey Plans Pricing
  plan_count: 7
  slug: juno-journey-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 18.4
      score: 15.3
      weight: 0.15
    base: 26.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 25.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juno-journey/juno-journey-2026-07-25T223331.png
security:
- kind: domain-security
  name: Juno Journey Domain Security
  slug: juno-journey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Juno Journey Trust Center
  slug: juno-journey-trust-center
  summary_line: ISO/IEC 27001, GDPR, CCPA
slug: juno-journey
tags:
- Company
- Learning and Development
- LMS
- Human Resources
- Employee Training
- Performance Management
- Skills Analytics
- Artificial Intelligence
- Software-as-a-Service
website: https://www.junojourney.com/
---
