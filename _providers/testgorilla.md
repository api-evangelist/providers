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
  url: https://www.testgorilla.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.testgorilla.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.testgorilla.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.testgorilla.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.testgorilla.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.testgorilla.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.testgorilla.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/testgorilla/security/testgorilla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/testgorilla-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.testgorilla.com/
- group: auth
  title: ''
  type: Security
  url: https://www.testgorilla.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/testgorilla/well-known/testgorilla-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/testgorilla-security.txt
- group: agent
  href: https://artifacts.apis.io/testgorilla/well-known/testgorilla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/testgorilla-well-known.yml
- group: auth
  href: https://artifacts.apis.io/testgorilla/security/testgorilla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testgorilla-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/testgorilla/security/testgorilla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/testgorilla-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/testgorilla/llms/testgorilla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/testgorilla-llms.txt
- group: commercial
  href: https://artifacts.apis.io/testgorilla/terms/testgorilla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/testgorilla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/testgorilla/privacy/testgorilla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/testgorilla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/testgorilla/compliance/testgorilla-compliance.yml
  title: ''
  type: Attestations
  url: compliance/testgorilla-compliance.yml
- group: other
  href: https://artifacts.apis.io/testgorilla/eligibility/testgorilla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/testgorilla-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/testgorilla/ai-preferences/testgorilla-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/testgorilla-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/testgorilla/data-license/testgorilla-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/testgorilla-data-license.yml
created: '2026-07-17'
description: TestGorilla is an AI-powered talent-assessment and skills-based hiring platform that helps organizations screen and evaluate candidates objectively. It offers a library of 350+ pre-employment tests (cognitive ability, personality, role-specific skills, coding, language, and situational judgement), AI interviews, and anti-cheating monitoring, and is used by companies such as PayPal, Equifax, and PepsiCo. TestGorilla advertises ATS integrations but does not publish a public self-serve developer API; this profile was surfaced as a portfolio company of Balderton Capital and Partech and enriched with the company's real public web, security, and trust surfaces.
image: https://www.testgorilla.com/favicon.png
layout: provider
modified: '2026-07-21'
name: TestGorilla
nav: Providers
network: true
overview: 'TestGorilla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Recruiting, Talent Assessment, and Skills Testing.


  TestGorilla''s developer surface includes pricing, engineering blog, signup flow, and 18 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 18.8
      score: 27.6
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.98
  coverage:
    artifact_dirs: 13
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
    operational_transparency: 9.5
  previous_composite: 21.0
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
screenshot: https://apis.io/screenshots/testgorilla/testgorilla-2026-09-02T163229.png
security:
- kind: domain-security
  name: TestGorilla Domain Security
  slug: testgorilla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TestGorilla Vulnerability Disclosure
  slug: testgorilla-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: TestGorilla Trust Center
  slug: testgorilla-trust-center
  summary_line: SOC 2
slug: testgorilla
tags:
- Company
- Hiring
- Recruiting
- Talent Assessment
- Skills Testing
- Pre-Employment Testing
- Human Resources
- AI Interviews
website: https://www.testgorilla.com/
---
