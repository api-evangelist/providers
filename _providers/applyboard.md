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
- group: company
  title: ''
  type: Website
  url: https://applyboard.com
- group: company
  title: ''
  type: About
  url: https://www.applyboard.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.applyboard.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.applyboard.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.applyboard.com/register
- group: start
  title: ''
  type: Login
  url: https://accounts.applyboard.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.applyboard.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.applyboard.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ApplyBoard
- group: auth
  href: https://artifacts.apis.io/applyboard/security/applyboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applyboard-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/applyboard/llms/applyboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/applyboard-llms.txt
- group: commercial
  href: https://artifacts.apis.io/applyboard/terms/applyboard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/applyboard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/applyboard/privacy/applyboard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/applyboard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/applyboard/eligibility/applyboard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/applyboard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/applyboard/ai-preferences/applyboard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/applyboard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/applyboard/data-license/applyboard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/applyboard-data-license.yml
created: '2026-07-17'
description: ApplyBoard is a study-abroad application platform that simplifies the international education journey by connecting students, recruitment partners, and partner schools on a single platform. Students explore and apply to more than 1,500 global universities and colleges across Canada, the United States, the United Kingdom, Ireland, Australia, and Germany, with supporting services spanning financial products, English-language test vouchers, and accommodation. ApplyBoard also operates ApplyProof, a document-verification and trust product. The company does not publish a public developer API, OpenAPI definition, or SDK; its programmatic surface (including ApplyProof) is partner-gated. It was surfaced as a portfolio company of 500 Global and profiled in the API Evangelist network.
image: https://www.applyboard.com/wp-content/uploads/2025/04/Home.png
layout: provider
modified: '2026-07-17'
name: ApplyBoard
nav: Providers
network: true
overview: 'ApplyBoard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, International Education, and Study Abroad.


  ApplyBoard''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/applyboard/applyboard-2026-07-25T200806.png
security:
- kind: domain-security
  name: ApplyBoard Domain Security
  slug: applyboard-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: applyboard
tags:
- Company
- Education
- EdTech
- International Education
- Study Abroad
- Student Recruitment
- Document Verification
website: https://applyboard.com
---
