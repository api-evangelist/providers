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
  url: https://www.cooleaf.com
- group: start
  title: ''
  type: Login
  url: https://login.cooleaf.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.cooleaf.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cooleaf.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cooleaf.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/cooleaf/security/cooleaf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cooleaf-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cooleaf/terms/cooleaf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cooleaf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cooleaf/privacy/cooleaf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cooleaf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cooleaf/eligibility/cooleaf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cooleaf-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cooleaf/data-license/cooleaf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cooleaf-data-license.yml
created: '2026-07-17'
description: Cooleaf is an employee engagement, recognition, and rewards platform built by ITA Group that helps HR and people leaders create lasting engagement across their organizations. The platform lets teams recognize peers, reward performance and KPIs, celebrate milestones and anniversaries, run pulse surveys and challenges, deliver training and programming, and surface engagement analytics through manager dashboards. Cooleaf meets employees where they already work by embedding recognition into Slack and Microsoft Teams and syncing people data through connectors like Zapier and Workday. Cooleaf is delivered as a closed SaaS product with a hosted web application and login; it does not publish a public developer API, SDKs, or API reference, so this API Evangelist profile captures its identity, domain-security posture, and the integration surface it exposes to customers rather than a developer program.
image: https://cdn.prod.website-files.com/60b6c64e1e75f27dc9711c26/68371334ff3a0d54526d43bb_og.png
layout: provider
modified: '2026-07-18'
name: Cooleaf
nav: Providers
network: true
overview: 'Cooleaf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Engagement, Employee Recognition, Rewards, and Human Resources.


  Cooleaf''s developer surface includes support and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.63
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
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
screenshot: https://apis.io/screenshots/cooleaf/cooleaf-2026-07-25T210401.png
security:
- kind: domain-security
  name: Cooleaf Domain Security
  slug: cooleaf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cooleaf
tags:
- Company
- Employee Engagement
- Employee Recognition
- Rewards
- Human Resources
- Employee Experience
- Surveys
- Software-as-a-Service
- Loyalty & Incentives
website: https://www.cooleaf.com
---
