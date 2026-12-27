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
  href: https://artifacts.apis.io/klarify/plans/klarify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klarify-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.klarify.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://intercom.help/klarify/en/
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/klarify/en/
- group: company
  title: ''
  type: Blog
  url: https://www.klarify.ca/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.klarify.ca/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.klarify.ca/auth/therapist/register
- group: start
  title: ''
  type: Login
  url: https://app.klarify.ca/auth/therapist/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.klarify.ca/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.klarify.ca/legal/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.klarify.ca/legal/cookies
- group: company
  title: ''
  type: About
  url: https://www.klarify.ca/about
- group: auth
  title: ''
  type: Compliance
  url: https://www.klarify.ca/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/klarify/llms/klarify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klarify-llms.txt
- group: design
  href: https://artifacts.apis.io/klarify/conformance/klarify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klarify-conformance.yml
- group: auth
  href: https://artifacts.apis.io/klarify/security/klarify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klarify-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/klarify/terms/klarify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klarify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klarify/privacy/klarify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klarify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/klarify/compliance/klarify-compliance.yml
  title: ''
  type: Attestations
  url: compliance/klarify-compliance.yml
- group: other
  href: https://artifacts.apis.io/klarify/eligibility/klarify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klarify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/klarify/ai-preferences/klarify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/klarify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/klarify/data-license/klarify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klarify-data-license.yml
created: '2026-07-17'
description: 'Klarify is a San Francisco and Canada based mental-health technology company building an AI assistant, "Klara", for licensed therapists. The product handles the administrative and operational work around therapy rather than the therapy itself: an AI scribe that turns recorded sessions into structured clinical notes across 20+ note formats, treatment-plan generation, clinical letters and assessment reports, insurance claim filing and form completion, session preparation, between-session client resources and worksheets, supervision prep, and visual session mindmaps, with support for many languages. Klarify also operates a public directory of licensed therapists and clinics across Canada and the US, where profiles, FAQs, and long-form articles are authored and verified by the clinicians themselves. The company states HIPAA, PIPEDA, PHIPA, and UK GDPR compliance, stores permanent records in Canada, deletes session audio after 14 days, and does not train models on customer session
  data. Founded in 2024 by Moody Abdul (CEO, previously co-founder of Circleback.ai) and Alexander Bergholm (CTO, formerly LLM infrastructure at Workday), Klarify is part of Y Combinator''s Spring 2026 batch. Klarify publishes no public developer API: its llms.txt explicitly marks paths under /api/ as internal infrastructure.'
image: https://framerusercontent.com/images/6YiZfnEHnH0uv93kB3FSdyMxXKk.png
layout: provider
modified: '2026-07-19'
name: Klarify
nav: Providers
network: true
overview: 'Klarify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Artificial Intelligence, and Clinical Documentation.


  Klarify''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Klarify Plans Pricing
  plan_count: 4
  slug: klarify-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 27.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.18
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 28.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: UK
      standard: uk-gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 3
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
screenshot: https://apis.io/screenshots/klarify/klarify-2026-07-25T223934.png
security:
- kind: domain-security
  name: Klarify Domain Security
  slug: klarify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klarify
tags:
- Company
- Healthcare
- Mental Health
- Artificial Intelligence
- Clinical Documentation
- Medical Records
- Insurance
- Practice Management
- Vertical SaaS
- Directory
website: https://www.klarify.ca/
---
