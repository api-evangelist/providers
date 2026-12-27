---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  title: ''
  type: Pricing
  url: https://www.patientdesk.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/patientdeskai/plans/patientdeskai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patientdeskai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/patientdeskai/security/patientdeskai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patientdeskai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/patientdeskai/conformance/patientdeskai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patientdeskai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/patientdeskai/conformance/patientdeskai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/patientdeskai-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.patientdesk.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.patientdesk.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.patientdesk.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.patientdesk.ai/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.patientdesk.ai/book-a-call
- group: agent
  href: https://artifacts.apis.io/patientdeskai/llms/patientdeskai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patientdeskai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/patientdeskai/terms/patientdeskai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/patientdeskai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/patientdeskai/privacy/patientdeskai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/patientdeskai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/patientdeskai/eligibility/patientdeskai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/patientdeskai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/patientdeskai/ai-preferences/patientdeskai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/patientdeskai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/patientdeskai/data-license/patientdeskai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/patientdeskai-data-license.yml
created: '2026-07-17'
description: Patientdesk.ai (Patientdesk AI, Inc.) is a California-based, Y Combinator-backed company building an AI-native operating system for dental practices. Its 24/7 AI phone receptionist handles inbound and outbound patient calls, appointment scheduling, real-time insurance verification during the call, automated payment collection and debt follow-up, intake, reminders, and lead generation. The product integrates directly with major dental practice management systems (Dentrix, Open Dental, Eaglesoft, Curve Dental, and others) to book patients straight into a clinic's calendar. Patientdesk.ai is HIPAA compliant, follows SOC 2 security standards, supports multiple languages, and is offered on month-to-month contracts. This profile was surfaced as a Y Combinator (Winter 2026) portfolio company and added to the API Evangelist network. No public developer/API surface (OpenAPI, docs, SDKs) is currently published; the company exposes a marketing site and a provider-authored llms.txt.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/patientdeskai.png
layout: provider
modified: '2026-07-20'
name: Patientdesk.ai
nav: Providers
network: true
overview: 'Patientdesk.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Dental, Artificial Intelligence, and Voice AI.


  Patientdesk.ai''s developer surface includes pricing, engineering blog, signup flow, and 13 more developer resources.'
plans:
- name: Patientdesk.ai Plans Pricing
  plan_count: 18
  slug: patientdeskai-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 24.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.13
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/patientdeskai/patientdeskai-2026-08-07T191553.png
security:
- kind: domain-security
  name: Patientdesk.ai Domain Security
  slug: patientdeskai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: patientdeskai
tags:
- Company
- Healthcare
- Dental
- Artificial Intelligence
- Voice AI
- Insurance Verification
- Scheduling
- Y Combinator
website: https://www.patientdesk.ai/
---
