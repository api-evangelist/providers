---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  type: Blog
  url: https://thesiscare.com/news
- group: company
  title: ''
  type: Website
  url: https://thesiscare.com/
- group: company
  title: ''
  type: About
  url: https://thesiscare.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thesiscare.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thesiscare.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://thesiscare.com/book-demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thesiscare
- group: auth
  href: https://artifacts.apis.io/thesis/security/thesis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thesis-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://thesiscare.com/security
- group: design
  href: https://artifacts.apis.io/thesis/conformance/thesis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thesis-conformance.yml
- group: auth
  href: https://artifacts.apis.io/thesis/security/thesis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thesis-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/thesis/terms/thesis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thesis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thesis/privacy/thesis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thesis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thesis/eligibility/thesis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thesis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thesis/ai-preferences/thesis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thesis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thesis/data-license/thesis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thesis-data-license.yml
created: '2026-07-17'
description: Thesis Care is a healthcare AI company that deploys clinical support agents backed by expert clinicians — nurses and care managers — to help physician groups, health systems, and health plans scale care management, care delivery, and clinical operations. Its platform pairs automation with human clinical oversight so work gets done end-to-end to deliver outcomes rather than create more work, handling the complex cases and edge scenarios that pure technology cannot. The company is SOC 2 Type II and HIPAA compliant and has announced a Series A round. Thesis Care publishes no public API or developer surface at this time; this API Evangelist profile captures the company's identity, security posture, and published compliance program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thesis.png
layout: provider
modified: '2026-10-06'
name: Thesis
nav: Providers
network: true
overview: 'Thesis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical, and Care Management.


  Thesis'' developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 12.1
      score: 13.5
      weight: 0.15
    base: 18.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thesis/thesis-2026-09-02T163514.png
security:
- kind: domain-security
  name: Thesis Domain Security
  slug: thesis-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Thesis Trust Center
  slug: thesis-trust-center
  summary_line: SOC 2, HIPAA
slug: thesis
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical
- Care Management
- Health Plans
- AI Agents
website: https://thesiscare.com/
---
