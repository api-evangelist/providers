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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.donut.com/
- group: operate
  title: ''
  type: Support
  url: https://help.donut.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://www.donut.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.donut.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.donut.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.donut.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/donut-ai
- group: auth
  title: ''
  type: Compliance
  url: https://trust.donut.com/
- group: auth
  href: https://artifacts.apis.io/donut/security/donut-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/donut-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/donut/security/donut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donut-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/donut/terms/donut-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/donut-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/donut/privacy/donut-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/donut-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/donut/compliance/donut-compliance.yml
  title: ''
  type: Attestations
  url: compliance/donut-compliance.yml
- group: other
  href: https://artifacts.apis.io/donut/eligibility/donut-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/donut-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/donut/data-license/donut-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/donut-data-license.yml
created: '2026-07-17'
description: Donut is an employee experience platform that helps companies design, automate, and scale people programs directly inside Slack and Microsoft Teams. Best known for its intro and coffee-chat pairing bot, Donut runs onboarding journeys, team-connection and watercooler programs, peer recognition, and engagement surveys, and imports data from 50+ HRIS systems (BambooHR, Greenhouse, Workday) alongside Zoom, Google Meet, and calendar integrations. It is trusted by 20,000+ teams including Anthropic, Figma, Carta, and Ramp. Donut authenticates users via Slack OAuth and is SOC 2 compliant. It does not currently publish a public developer API; its GitHub organization ships a Slack app template and internal tooling.
image: https://www.donut.com/wp-content/uploads/2018/02/donut_face_100@2x.v1.png
layout: provider
modified: '2026-07-18'
name: Donut
nav: Providers
network: true
overview: 'Donut is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Employee Experience, Slack, and Microsoft Teams.


  Donut''s developer surface includes support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 18.8
      score: 14.3
      weight: 0.15
    base: 17.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donut/donut-2026-07-25T212257.png
security:
- kind: domain-security
  name: Donut Domain Security
  slug: donut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Donut Trust Center
  slug: donut-trust-center
  summary_line: SOC 2
slug: donut
tags:
- Company
- Collaboration
- Employee Experience
- Slack
- Microsoft Teams
- Onboarding
- Team Building
- Recognition
- Human Resources
website: https://www.donut.com/
---
