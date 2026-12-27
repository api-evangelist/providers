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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sage-care/security/sage-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sage-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sagecare.ai
- group: company
  title: ''
  type: Blog
  url: https://sagecare.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.sagecare.ai
- group: start
  title: ''
  type: Login
  url: https://app.sagecare.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sagecare.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sagecare.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:team@sagecare.ai
- group: auth
  href: https://artifacts.apis.io/sage-care/security/sage-care-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sage-care-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.delve.co/sage
- group: commercial
  href: https://artifacts.apis.io/sage-care/terms/sage-care-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sage-care-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sage-care/privacy/sage-care-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sage-care-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sage-care/compliance/sage-care-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sage-care-compliance.yml
- group: other
  href: https://artifacts.apis.io/sage-care/eligibility/sage-care-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sage-care-eligibility.yml
created: '2026-07-17'
description: Sage Care (sagecare.ai) builds an AI-native, HIPAA-compliant software platform made exclusively for home care agencies. Its product bundles an AI receptionist, a purpose-built CRM, an AI notetaker and a clinical scribe that automate the intake, referral, scheduling and documentation work that home care operators handle every day. Sage Care integrates with existing home care management systems such as WellSky and AxisCare rather than replacing them, and ships native iOS and desktop applications for caregivers and office staff. The company is backed by General Catalyst and surfaced through its portfolio. As of this enrichment pass Sage Care publishes no public developer API, OpenAPI/AsyncAPI specification, SDKs, or developer documentation — it is an application vendor rather than an API provider, so this profile captures company identity and security/compliance posture only.
image: https://framerusercontent.com/images/DqF2ppjl3yuptDplcch4cRGM.png
layout: provider
modified: '2026-07-21'
name: Sage Care
nav: Providers
network: true
overview: 'Sage Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Artificial Intelligence, and CRM.


  Sage Care''s developer surface includes engineering blog, signup flow, support, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 12.1
      score: 9.9
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sage-care/sage-care-2026-09-02T154257.png
security:
- kind: domain-security
  name: Sage Care Domain Security
  slug: sage-care-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sage Care Trust Center
  slug: sage-care-trust-center
  summary_line: HIPAA
slug: sage-care
tags:
- Company
- Healthcare
- Home Care
- Artificial Intelligence
- CRM
- HIPAA
- Health Assurance
website: https://sagecare.ai
---
