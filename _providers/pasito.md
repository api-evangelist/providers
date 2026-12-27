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
  url: https://pasito.ai/
- group: company
  title: ''
  type: Blog
  url: https://pasito.ai/resources/blog
- group: start
  title: ''
  type: Login
  url: https://app.pasito.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pasito.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pasito.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/pasito/security/pasito-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pasito-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pasito.ai/security
- group: agent
  href: https://artifacts.apis.io/pasito/llms/pasito-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pasito-llms.txt
- group: auth
  href: https://artifacts.apis.io/pasito/security/pasito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pasito-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pasito/terms/pasito-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pasito-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pasito/privacy/pasito-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pasito-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pasito/compliance/pasito-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pasito-compliance.yml
- group: other
  href: https://artifacts.apis.io/pasito/eligibility/pasito-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pasito-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pasito/ai-preferences/pasito-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pasito-ai-preferences.yml
created: '2026-07-17'
description: Pasito is an AI-native workspace for employee benefits that helps benefits consultants, insurance carriers, and employers simplify every part of the benefits journey — from proposal and quoting through enrollment to year-round employee engagement — using agentic AI workflows. The platform turns unstructured plan documents and census data into a structured data layer that powers a conversational AI benefits assistant, automated proposal/RFP intake, benefits guides and microsites, decision support, and communications. Pasito reports supporting over 6.6 million employees, managing $106B in premiums, and serving 3,600+ employers, integrating with 950+ TPA systems and 260+ HRIS platforms. Backed by Google, Y Combinator, and Core Innovation Capital, the company is building a public-facing API but does not yet publish a developer portal, documentation, or API reference.
image: https://pasito.ai/wp-content/uploads/2024/03/pasito-sq-logo.png
layout: provider
modified: '2026-07-20'
name: Pasito
nav: Providers
network: true
overview: 'Pasito is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Benefits, Insurance, Artificial Intelligence, and Insurtech.


  Pasito''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 16.6
      score: 13.9
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.08
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pasito/pasito-2026-08-07T191530.png
security:
- kind: domain-security
  name: Pasito Domain Security
  slug: pasito-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pasito Trust Center
  slug: pasito-trust-center
  summary_line: SOC 2, HIPAA
slug: pasito
tags:
- Company
- Employee Benefits
- Insurance
- Artificial Intelligence
- Insurtech
- Human Resources
- Health
- AI Agents
website: https://pasito.ai/
---
