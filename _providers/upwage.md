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
- group: auth
  href: https://artifacts.apis.io/upwage/security/upwage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upwage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upwage.com/
- group: company
  title: ''
  type: Blog
  url: https://www.upwage.com/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.upwage.com/trust
- group: auth
  title: ''
  type: Compliance
  url: https://www.upwage.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upwage.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upwage.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://account.upwage.com/
- group: agent
  href: https://artifacts.apis.io/upwage/llms/upwage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upwage-llms.txt
- group: other
  href: https://artifacts.apis.io/upwage/compliance/upwage-compliance.yml
  title: ''
  type: Attestations
  url: compliance/upwage-compliance.yml
created: '2026-07-17'
description: Upwage is an AI interview platform that helps employers hire faster and more fairly with lower turnover. Its emotionally intelligent AI interviewer conducts 24/7 multilingual candidate screening, scoring competencies consistently to reduce bias in high-volume hiring across retail, healthcare, logistics, and staffing, with ATS integrations including Ashby, Greenhouse, iCIMS, Lever, SmartRecruiters, and Workday. Founded by Diana Tsai and Greg Call and backed by Bloomberg Beta, Upwage publishes a SOC 2 Type 2 trust center with third-party bias audits, but no public developer API surface yet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upwage.png
layout: provider
modified: '2026-07-21'
name: Upwage
nav: Providers
network: true
overview: 'Upwage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Recruiting, Artificial Intelligence, and Human Resources.


  Upwage''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 18.8
      score: 13.3
      weight: 0.15
    base: 14.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upwage/upwage-2026-09-02T165143.png
security:
- kind: domain-security
  name: Upwage Domain Security
  slug: upwage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Upwage Trust Center
  slug: upwage-trust-center
  summary_line: SOC 2 Type 2, GDPR, CCPA
slug: upwage
tags:
- Company
- Hiring
- Recruiting
- Artificial Intelligence
- Human Resources
- Talent Acquisition
- Interviews
website: https://www.upwage.com/
---
