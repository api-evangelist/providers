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
  href: https://artifacts.apis.io/chimelabs-holdings-pty-ltd/plans/chimelabs-holdings-pty-ltd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chimelabs-holdings-pty-ltd-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://chimelabs.ai
- group: company
  title: ''
  type: Blog
  url: https://chimelabs.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://chimelabs.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.chimelabs.ai/get-started
- group: start
  title: ''
  type: Login
  url: https://platform.chimelabs.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@chimelabs.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chimelabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chimelabs.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/chimelabs-holdings-pty-ltd/llms/chimelabs-holdings-pty-ltd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chimelabs-holdings-pty-ltd-llms.txt
- group: auth
  href: https://artifacts.apis.io/chimelabs-holdings-pty-ltd/security/chimelabs-holdings-pty-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chimelabs-holdings-pty-ltd-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/chimelabs-holdings-pty-ltd/terms/chimelabs-holdings-pty-ltd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chimelabs-holdings-pty-ltd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chimelabs-holdings-pty-ltd/privacy/chimelabs-holdings-pty-ltd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chimelabs-holdings-pty-ltd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chimelabs-holdings-pty-ltd/eligibility/chimelabs-holdings-pty-ltd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chimelabs-holdings-pty-ltd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chimelabs-holdings-pty-ltd/ai-preferences/chimelabs-holdings-pty-ltd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chimelabs-holdings-pty-ltd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chimelabs-holdings-pty-ltd/data-license/chimelabs-holdings-pty-ltd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chimelabs-holdings-pty-ltd-data-license.yml
created: '2026-07-17'
description: Chime Labs (Chimelabs Holdings PTY LTD) builds an AI voice receptionist and call-automation platform purpose-built for Australian trades and service businesses — plumbers, electricians, HVAC, locksmiths, pest control, cleaners and other on-the-tools operators. The AI answers missed inbound calls 24/7, qualifies and captures job details in natural Australian English, books work into scheduling and field-service systems (ServiceM8, Simpro, ServiceTitan, AroFlo, Fergus, Acuity Scheduling and Google Calendar), runs outbound calls, and turns quote calls into sent quotes automatically. Founded in 2025 in Sydney, Australia by Alexis Griveau (CEO) and Mathew Pretel and backed by 500 Global. The company operates a customer-facing SaaS product at platform.chimelabs.ai; it does not currently publish a public developer API, SDK, or OpenAPI surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chimelabs-holdings-pty-ltd.png
layout: provider
modified: '2026-07-18'
name: Chimelabs
nav: Providers
network: true
overview: 'Chimelabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice, Receptionist, and Telephony.


  Chimelabs'' developer surface includes engineering blog, pricing, signup flow, support, and 12 more developer resources.'
plans:
- name: Chimelabs Plans Pricing
  plan_count: 12
  slug: chimelabs-holdings-pty-ltd-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 19.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chimelabs-holdings-pty-ltd/chimelabs-holdings-pty-ltd-2026-07-25T205219.png
security:
- kind: domain-security
  name: Chimelabs Domain Security
  slug: chimelabs-holdings-pty-ltd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chimelabs-holdings-pty-ltd
tags:
- Company
- Artificial Intelligence
- Voice
- Receptionist
- Telephony
- Scheduling
- Field Service Management
- Trade
- Australia
- Automation
- Lead Generation
- CRM
website: https://chimelabs.ai
---
