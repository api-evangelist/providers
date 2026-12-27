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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.jobandtalent.com
- group: company
  title: ''
  type: Blog
  url: https://www.jobandtalent.com/companies/blog
- group: operate
  title: ''
  type: Support
  url: https://jobandtalent-us.kustomer.help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jobandtalent.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jobandtalent.com/legal/privacy-notice
- group: auth
  title: ''
  type: Security
  url: https://www.jobandtalent.com/legal/vulnerability-disclosure-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.jobandtalent.com/security
- group: auth
  href: https://artifacts.apis.io/jobandtalent/well-known/jobandtalent-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobandtalent-security.txt
- group: agent
  href: https://artifacts.apis.io/jobandtalent/well-known/jobandtalent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobandtalent-well-known.yml
- group: auth
  href: https://artifacts.apis.io/jobandtalent/security/jobandtalent-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jobandtalent-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jobandtalent/security/jobandtalent-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jobandtalent-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jobandtalent/security/jobandtalent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobandtalent-domain-security.yml
- group: other
  href: https://artifacts.apis.io/jobandtalent/privacy/jobandtalent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jobandtalent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jobandtalent/compliance/jobandtalent-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jobandtalent-compliance.yml
created: '2026-07-17'
description: Jobandtalent is an AI-powered workforce marketplace that connects companies with reliable staff for temporary and permanent roles across logistics, warehousing, manufacturing, retail, and hospitality. Its platform combines a worker-facing mobile app for finding shifts and jobs with an employer-facing business platform for recruitment, shift planning, attendance management, and performance coaching. Founded in Spain and backed by Atomico, Jobandtalent operates across Europe, the US, and Latin America. This API Evangelist profile tracks the company's public developer, security, and compliance surface; the company publishes no public developer API at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jobandtalent.png
layout: provider
modified: '2026-07-19'
name: Jobandtalent
nav: Providers
network: true
overview: 'Jobandtalent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Staffing, Workforce, and Recruiting.


  Jobandtalent''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 18.8
      score: 27.6
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.44
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 9.5
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobandtalent/jobandtalent-2026-07-25T223212.png
security:
- kind: domain-security
  name: Jobandtalent Domain Security
  slug: jobandtalent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jobandtalent Vulnerability Disclosure
  slug: jobandtalent-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Jobandtalent Trust Center
  slug: jobandtalent-trust-center
  summary_line: ISO 27001, GDPR
slug: jobandtalent
tags:
- Company
- Marketplace
- Staffing
- Workforce
- Recruiting
- Employment
- Human Resources
website: https://www.jobandtalent.com
---
