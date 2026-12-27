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
  url: https://www.houserx.com/
- group: company
  title: ''
  type: About
  url: https://www.houserx.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.houserx.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.houserx.com/contact
- group: start
  title: ''
  type: Login
  url: https://platform.houserx.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/houserx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.houserx.com/customer-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.houserx.com/legalandprivacy
- group: auth
  href: https://artifacts.apis.io/house-rx/security/house-rx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/house-rx-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.houserx.com/
- group: auth
  href: https://artifacts.apis.io/house-rx/security/house-rx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/house-rx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/house-rx/llms/house-rx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/house-rx-llms.txt
- group: commercial
  href: https://artifacts.apis.io/house-rx/terms/house-rx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/house-rx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/house-rx/privacy/house-rx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/house-rx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/house-rx/compliance/house-rx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/house-rx-compliance.yml
- group: docs
  href: https://artifacts.apis.io/house-rx/ai-preferences/house-rx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/house-rx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/house-rx/data-license/house-rx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/house-rx-data-license.yml
created: '2026-07-17'
description: 'House Rx is a healthcare technology company that equips independent specialty and community clinics to run in-house, medically integrated dispensing pharmacies. Founded in 2021, its cloud platform — built by specialty pharmacists and physicians — supports the full specialty-medication workflow: prior authorization, financial counseling and copay assistance, fulfillment tools, scalable patient outreach and messaging, real-time operational analytics, and EHR integration so physicians and pharmacists collaborate on patient care. House Rx is SOC 2 compliant and backed by First Round, Bessemer Venture Partners, Khosla Ventures, Maverick Ventures, 1984 Ventures, and Character Ventures. House Rx does not publish a public developer API; this profile captures its company identity, security posture, and public web properties.'
image: https://cdn.prod.website-files.com/621e878160536fb079e8e0b9/6220b7041a295f8f82c67080_Logo.svg
layout: provider
modified: '2026-07-19'
name: House Rx
nav: Providers
network: true
overview: 'House Rx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Specialty Pharmacy, Pharmacy, and Medically Integrated Dispensing.


  House Rx''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 19.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.95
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/house-rx/house-rx-2026-07-25T221524.png
security:
- kind: domain-security
  name: House Rx Domain Security
  slug: house-rx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: House Rx Trust Center
  slug: house-rx-trust-center
  summary_line: SOC 2, HIPAA
slug: house-rx
tags:
- Company
- Healthcare
- Specialty Pharmacy
- Pharmacy
- Medically Integrated Dispensing
- Prior Authorization
- Health Tech
- EHR Integration
- Patient Care
website: https://www.houserx.com/
---
