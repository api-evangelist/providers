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
  href: https://artifacts.apis.io/mochacare/security/mochacare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mochacare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mochacare.com/
- group: company
  title: ''
  type: About
  url: https://www.mochacare.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mochacare.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mochacare.com/terms
- group: commercial
  href: https://artifacts.apis.io/mochacare/terms/mochacare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mochacare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mochacare/privacy/mochacare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mochacare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mochacare/eligibility/mochacare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mochacare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mochacare/ai-preferences/mochacare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mochacare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mochacare/data-license/mochacare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mochacare-data-license.yml
created: '2026-07-17'
description: 'MochaCare is an AI-powered operations platform for home care agencies and care facilities, combining human virtual assistants with AI agents to run hiring, scheduling, and client-intake operations end-to-end. The company offers two products: Mocha Managed, a 24/7 managed service where its team handles hiring and scheduling, and Mocha Tools, an AI software platform featuring an applicant tracking system, automated shift scheduling, shift-coverage management, document collection, and growth analytics. MochaCare builds custom integrations with existing care-agency systems (WellSky, AxisCare, AlayaCare), plus hiring and communication tools (Indeed, RingCentral), but does not publish a public developer API, developer portal, or API documentation. A Y Combinator portfolio company founded by Nick Walker and Pranav Uppiliappan.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mochacare.png
layout: provider
modified: '2026-07-20'
name: Mochacare
nav: Providers
network: true
overview: Mochacare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Care, Healthcare, Care Agencies, and Staffing.
random_paper: 11
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mochacare/mochacare-2026-08-07T183858.png
security:
- kind: domain-security
  name: Mochacare Domain Security
  slug: mochacare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mochacare
tags:
- Company
- Home Care
- Healthcare
- Care Agencies
- Staffing
- Scheduling
- Applicant Tracking
- AI Agents
- Virtual Assistants
- Y Combinator
website: https://www.mochacare.com/
---
