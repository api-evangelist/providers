---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: commercial
  title: ''
  type: Pricing
  url: https://www.digitalowl.com/use-cases/mass-tort
- group: commercial
  href: https://artifacts.apis.io/digitalowl/plans/digitalowl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digitalowl-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.digitalowl.com/
- group: company
  title: ''
  type: About
  url: https://www.digitalowl.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.digitalowl.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.digitalowl.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.digitalowl.com/self-serve
- group: start
  title: ''
  type: Login
  url: https://us.digitalowl.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digitalowl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitalowl.com/privacy
- group: auth
  href: https://artifacts.apis.io/digitalowl/security/digitalowl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/digitalowl-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.digitalowl.com/trust
- group: auth
  href: https://artifacts.apis.io/digitalowl/security/digitalowl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitalowl-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/digitalowl/llms/digitalowl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digitalowl-llms.txt
- group: commercial
  href: https://artifacts.apis.io/digitalowl/terms/digitalowl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digitalowl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digitalowl/privacy/digitalowl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digitalowl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digitalowl/compliance/digitalowl-compliance.yml
  title: ''
  type: Attestations
  url: compliance/digitalowl-compliance.yml
- group: other
  href: https://artifacts.apis.io/digitalowl/eligibility/digitalowl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digitalowl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/digitalowl/data-license/digitalowl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/digitalowl-data-license.yml
created: '2026-07-17'
description: DigitalOwl is an AI-powered platform that transforms unstructured medical records into structured, actionable data for the life insurance, property & casualty insurance, and legal industries. Its products (View, Triage, Connect, Chat, Workflows, and Case Notes) automate medical record review, summarization, triage, and data extraction to accelerate underwriting, claims processing, and legal demand-package analysis. The Connect Data API maps source documents, classifications, and medical mentions (conditions, procedures, medications) into structured layers for integration into existing carrier and law-firm systems. DigitalOwl operates on AWS and Google Cloud with SOC 2 (Type II), HIPAA, and GDPR compliance. It was surfaced as a portfolio company of Insight Partners and enriched into the API Evangelist network.
image: https://cdn.prod.website-files.com/65dd6e276b50f5a766bd10d0/662e8db7163f23fdaf09c175_Home_DigitalOwl.png
layout: provider
modified: '2026-07-18'
name: DigitalOwl
nav: Providers
network: true
overview: 'DigitalOwl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Insurance, Insurtech, and Medical Records.


  DigitalOwl''s developer surface includes pricing, engineering blog, support, signup flow, and 15 more developer resources.'
plans:
- name: DigitalOwl Plans Pricing
  plan_count: 0
  slug: digitalowl-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 16.6
      score: 13.0
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digitalowl/digitalowl-2026-07-25T212028.png
security:
- kind: domain-security
  name: DigitalOwl Domain Security
  slug: digitalowl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DigitalOwl Trust Center
  slug: digitalowl-trust-center
  summary_line: SOC 2, SOC 2 Type II, HIPAA, GDPR
slug: digitalowl
tags:
- Company
- Healthcare
- Insurance
- Insurtech
- Medical Records
- Underwriting
- Claims
- Legal Tech
- Artificial Intelligence
- Data API
website: https://www.digitalowl.com/
---
