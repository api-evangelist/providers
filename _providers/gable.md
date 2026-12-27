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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://gable.to/
- group: company
  title: ''
  type: Blog
  url: https://www.gable.to/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gable.to/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.gable.to/login
- group: start
  title: ''
  type: Login
  url: https://app.gable.to/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gable.to/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gable.to/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/gable-inc/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://intercom.help/gable-inc/en/
- group: auth
  href: https://artifacts.apis.io/gable/security/gable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gable-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.gable.to/security
- group: auth
  href: https://artifacts.apis.io/gable/security/gable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gable/terms/gable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gable/privacy/gable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gable/compliance/gable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gable-compliance.yml
- group: other
  href: https://artifacts.apis.io/gable/eligibility/gable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gable/ai-preferences/gable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gable/data-license/gable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gable-data-license.yml
created: '2026-07-17'
description: Gable is an all-in-one workplace management platform that connects people, spaces, and data with AI-driven insights for hybrid and in-office teams. The platform provides desk and room booking, room scheduling, visitor management, and event planning, plus on-demand access to a global network of 20,000+ premium coworking spaces across 900+ cities. Gable surfaces office-utilization analytics that compare intended versus actual attendance to inform real estate and cost decisions, and integrates with Slack, Microsoft Teams, Outlook, Google Calendar, Okta, Workday, Brivo, and Rippling. A Gable booking API plus SSO and SCIM support enable programmatic and enterprise administration of the workplace estate.
image: https://cdn.prod.website-files.com/65f1cea8cbf3c39a6695af71/6605617914b179cf3a47978b_Group%206894.png
layout: provider
modified: '2026-07-19'
name: Gable
nav: Providers
network: true
overview: 'Gable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workplace Management, Desk Booking, Hybrid Work, and Room Scheduling.


  Gable''s developer surface includes engineering blog, pricing, signup flow, support, and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.61
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gable/gable-2026-07-25T215351.png
security:
- kind: domain-security
  name: Gable Domain Security
  slug: gable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gable Trust Center
  slug: gable-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR, CCPA
slug: gable
tags:
- Company
- Workplace Management
- Desk Booking
- Hybrid Work
- Room Scheduling
- Visitor Management
- Co-Working
- Real Estate Analytics
website: https://gable.to/
---
