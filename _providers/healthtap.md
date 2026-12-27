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
  href: https://artifacts.apis.io/healthtap/security/healthtap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthtap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healthtap.com/
- group: company
  title: ''
  type: Blog
  url: https://www.healthtap.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.healthtap.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.healthtap.com/features-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.healthtap.com/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.healthtap.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healthtap.com/privacy/statement/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HealthTap
- group: auth
  title: ''
  type: Compliance
  url: https://www.healthtap.com/security/
- group: auth
  href: https://artifacts.apis.io/healthtap/security/healthtap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/healthtap-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/healthtap/well-known/healthtap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthtap-well-known.yml
- group: design
  href: https://artifacts.apis.io/healthtap/conformance/healthtap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthtap-conformance.yml
- group: design
  href: https://artifacts.apis.io/healthtap/lifecycle/healthtap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/healthtap-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/healthtap/packages/healthtap-packages.yml
  title: ''
  type: Packages
  url: packages/healthtap-packages.yml
- group: agent
  href: https://artifacts.apis.io/healthtap/llms/healthtap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthtap-llms.txt
- group: other
  title: Forge Global secondary listing
  type: SecondaryMarket
  url: https://forgeglobal.com/healthtap_stock/
- group: commercial
  href: https://artifacts.apis.io/healthtap/terms/healthtap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/healthtap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/healthtap/privacy/healthtap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/healthtap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/healthtap/compliance/healthtap-compliance.yml
  title: ''
  type: Attestations
  url: compliance/healthtap-compliance.yml
- group: other
  href: https://artifacts.apis.io/healthtap/eligibility/healthtap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/healthtap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/healthtap/ai-preferences/healthtap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/healthtap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/healthtap/data-license/healthtap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/healthtap-data-license.yml
created: '2026-08-04'
description: 'HealthTap is a United States virtual primary care medical group and telehealth technology company. It operates a nationwide network of board-certified, U.S.-licensed physicians covering all 50 states and Washington, D.C., and delivers video and phone visits for primary care, urgent care, chronic condition management and preventive care, plus 90-day follow-up text messaging with the treating doctor, prescription and lab ordering, and Dr. A.I. symptom triage. It sells direct to consumers on a monthly membership plus a per-visit fee, is in network with commercial and Medicare plans, and is deployed white-labeled or co-branded with employers, health plans, health systems and retailers. HealthTap previously operated a public developer platform, HealthTap Cloud (developers.healthtap.com, launched November 2016), which offered REST APIs and iOS/Android SDKs over its HOPES health operating system; that portal no longer resolves in DNS and HealthTap publishes no public API documentation,
  OpenAPI, GraphQL, AsyncAPI or MCP surface today. Partner data exchange runs through contracted integrations such as Commure and Health Gorilla. Sector: healthtech.'
layout: provider
modified: '2026-08-04'
name: HealthTap
nav: Providers
network: true
overview: 'HealthTap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Telehealth, Virtual Care, and Healthcare.


  HealthTap''s developer surface includes engineering blog, support, pricing, signup flow, and 19 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 23.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.61
  coverage:
    artifact_dirs: 16
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 23.6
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthtap/healthtap-2026-08-07T170028.png
security:
- kind: domain-security
  name: HealthTap Domain Security
  slug: healthtap-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: HealthTap Trust Center
  slug: healthtap-trust-center
  summary_line: SOC 2 Type 2, HIPAA
slug: healthtap
tags:
- Company
- Health Tech
- Telehealth
- Virtual Care
- Healthcare
- Primary Care
- Digital Health
website: https://www.healthtap.com/
---
