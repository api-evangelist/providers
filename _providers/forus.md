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
  type: Blog
  url: https://forus.com/stories
- group: company
  title: ''
  type: Website
  url: https://forus.com/
- group: company
  title: ''
  type: Blog
  url: https://build.forus.com/
- group: start
  title: ''
  type: SignUp
  url: https://provider.forus.com/signup
- group: start
  title: ''
  type: Login
  url: https://provider.forus.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forus.com/pp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forus.com/tou
- group: auth
  href: https://artifacts.apis.io/forus/security/forus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/forus-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.forus.com/
- group: auth
  title: ''
  type: Security
  url: https://security.forus.com/
- group: auth
  href: https://artifacts.apis.io/forus/security/forus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forus/security/forus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/forus/llms/forus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forus-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forushq/
- group: other
  title: ''
  type: X
  url: https://x.com/forus
- group: commercial
  href: https://artifacts.apis.io/forus/terms/forus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forus/privacy/forus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forus/eligibility/forus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/forus/ai-preferences/forus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/forus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/forus/data-license/forus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/forus-data-license.yml
created: '2026-07-17'
description: 'Forus (formerly Tandem) is an AI-powered healthcare technology company operating a network that connects physicians, pharmacies, payers, and biopharmaceutical companies to accelerate patient access to prescribed medicines. Its platform automates the administrative work between a clinical decision and treatment initiation: insurance prior authorization, AI-generated denial appeals, financial-assistance enrollment, benefit verification, and pharmacy fulfillment routing. Forus is embedded in physician workflows across most U.S. zip codes and is SOC 2 Type II and HIPAA compliant. It offers no public developer API, OpenAPI spec, or SDKs; this profile captures the company''s public web, trust, and security surface.'
image: https://cdn.sanity.io/images/t4ez5tge/production/556e864feed2af4c4e4bcc871f82e58386a30ecb-1200x630.png
layout: provider
modified: '2026-10-06'
name: Forus
nav: Providers
network: true
overview: 'Forus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Prior Authorization, and Patient Access.


  Forus'' developer surface includes engineering blog, signup flow, and 18 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 11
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
    operational_transparency: 9.5
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forus/forus-2026-08-07T165425.png
security:
- kind: domain-security
  name: Forus Domain Security
  slug: forus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Forus Vulnerability Disclosure
  slug: forus-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Forus Trust Center
  slug: forus-trust-center
  summary_line: SOC 2, HIPAA
slug: forus
tags:
- Company
- Healthcare
- Health IT
- Prior Authorization
- Patient Access
- Pharmacy
- Artificial Intelligence
- Biopharma
website: https://forus.com/
---
