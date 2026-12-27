---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI-powered virtual employee API for website visitor engagement, lead capture, appointment booking, and e‑commerce conversion.
  name: ClaraConverts API
  slug: claraconverts-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/claraconverts-com/plans/claraconverts-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/claraconverts-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/claraconverts-com/llms/claraconverts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/claraconverts-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/claraconverts-com/well-known/claraconverts-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/claraconverts-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/claraconverts-com/hosts/claraconverts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/claraconverts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/claraconverts-com/vendors/claraconverts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/claraconverts-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://claraconverts.com/login
- group: auth
  href: https://artifacts.apis.io/claraconverts-com/security/claraconverts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/claraconverts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://claraconverts.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://claraconverts.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://claraconverts.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://claraconverts.com/privacy
- group: commercial
  href: https://artifacts.apis.io/claraconverts-com/terms/claraconverts-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/claraconverts-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/claraconverts-com/privacy/claraconverts-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/claraconverts-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/claraconverts-com/eligibility/claraconverts-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/claraconverts-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/claraconverts-com/ai-preferences/claraconverts-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/claraconverts-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/claraconverts-com/data-license/claraconverts-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/claraconverts-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://claraconverts.com/.well-known/agent-skills/index.json
created: '2026-11-03'
description: ClaraConverts provides an AI-powered virtual employee that engages website visitors in real-time chat and voice, capturing leads, booking appointments, handling service requests, and driving e‑commerce conversions. It integrates with major CRMs, calendars, and shopping platforms, offering a one‑line install for WordPress, Webflow, Squarespace and more, with plans for agencies, multi‑site businesses, and enterprises.
image: https://claraconverts.com/static/og-default.png
layout: provider
modified: '2026-11-03'
name: ClaraConverts
nav: Providers
network: true
overview: 'ClaraConverts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Chatbot, Lead Capture, Appointment Booking, Ecommerce Checkout, and CRM Integration.


  ClaraConverts'' developer surface includes pricing and 16 more developer resources.'
plans:
- name: ClaraConverts Plans Pricing
  plan_count: 3
  slug: claraconverts-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 24.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ClaraConverts Domain Security
  slug: claraconverts-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: claraconverts-com
tags:
- AI Chatbot
- Lead Capture
- Appointment Booking
- Ecommerce Checkout
- CRM Integration
- Web agency tools
website: https://claraconverts.com/
---
