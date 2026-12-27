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
  url: https://www.lecturio.com/
- group: operate
  title: ''
  type: Support
  url: https://lecturio-medical.zendesk.com/hc/
- group: company
  title: ''
  type: Blog
  url: https://www.lecturio.com/student-blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lecturio
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lecturio.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.lecturio.com/
- group: start
  title: ''
  type: Login
  url: https://app.lecturio.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lecturio.com/termsofuse/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lecturio.com/dataprotection/
- group: auth
  title: ''
  type: Security
  url: https://www.lecturio.com/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/lecturio/well-known/lecturio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lecturio-security.txt
- group: agent
  href: https://artifacts.apis.io/lecturio/well-known/lecturio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lecturio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lecturio/security/lecturio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lecturio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lecturio/security/lecturio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lecturio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lecturio/llms/lecturio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lecturio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lecturio/terms/lecturio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lecturio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lecturio/privacy/lecturio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lecturio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lecturio/eligibility/lecturio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lecturio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lecturio/ai-preferences/lecturio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lecturio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lecturio/data-license/lecturio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lecturio-data-license.yml
created: '2026-07-17'
description: Lecturio is a medical and nursing education technology company headquartered in Leipzig, Germany (Lecturio GmbH), serving more than 500,000 learners and educators across 175+ countries. The platform combines video lectures, concept pages, spaced-repetition quizzes, and AI-tutored question banks covering 20+ preclinical and clinical subjects, with exam preparation for USMLE, NBME, COMLEX, MCAT, PANCE, NCLEX-RN, and international licensure exams such as the Saudi SNLE. Alongside the direct-to-student Lecturio Medical and Lecturio Nursing products, the company sells institutional platforms to medical schools, nursing schools, hospitals, and residency programs under the Healer (clinical reasoning), SimTutor (simulation authoring), and SIMTICS (procedural simulation) brands. Lecturio publishes no public developer API or developer portal; its public machine-readable surface consists of an RFC 9116 security.txt, a self-managed vulnerability disclosure policy, and a Rank Math generated
  llms.txt.
image: https://cdn.lecturio.com/assets/lecturio_logo_ocean.svg
layout: provider
modified: '2026-07-19'
name: Lecturio
nav: Providers
network: true
overview: 'Lecturio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Education, EdTech, and Medical Education.


  Lecturio''s developer surface includes support, engineering blog, pricing, signup flow, and 16 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 18.4
      score: 21.9
      weight: 0.15
    base: 17.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 45.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lecturio/lecturio-2026-08-07T182846.png
security:
- kind: domain-security
  name: Lecturio Domain Security
  slug: lecturio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lecturio Vulnerability Disclosure
  slug: lecturio-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: lecturio
tags:
- Company
- Ai Enterprise Software
- Education
- EdTech
- Medical Education
- Nursing Education
- E-Learning
- Healthcare
- Exam Preparation
- Simulation
website: https://www.lecturio.com/
---
