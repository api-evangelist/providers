---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/veeza-ai/plans/veeza-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veeza-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.veeza.ai/en/privacy
- group: auth
  href: https://artifacts.apis.io/veeza-ai/authentication/veeza-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veeza-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/veeza-ai/llms/veeza-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veeza-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/veeza-ai/well-known/veeza-ai-veeza-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veeza-ai-veeza-security.txt
- group: auth
  href: https://artifacts.apis.io/veeza-ai/well-known/veeza-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veeza-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/veeza-ai/well-known/veeza-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veeza-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/veeza-ai/hosts/veeza-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veeza-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/veeza-ai/vendors/veeza-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veeza-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/veeza-ai/security/veeza-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veeza-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veeza-ai/security/veeza-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veeza-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veeza.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.veeza.ai/en/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://www.veeza.ai/en/ai
- group: operate
  title: ''
  type: Support
  url: https://www.veeza.ai/en/about#contact
- group: company
  title: ''
  type: Newsroom
  url: https://www.veeza.ai/en/press
- group: start
  title: ''
  type: SignUp
  url: https://www.veeza.ai/en/signup
- group: start
  title: ''
  type: Login
  url: https://www.veeza.ai/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veeza.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veeza.ai/en/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veeza-ai
- group: other
  title: ''
  type: X
  url: https://x.com/VeezaAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.veeza.ai/en/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.veeza.ai/en/privacy
created: '2026-12-24'
description: Veeza AI (Veeza AI, Inc., a Delaware corporation based in New Cairo, Egypt; Y Combinator F26) is an AI travel agent for tourist visas applied for through the Cairo and Alexandria visa centres. It fills Schengen, UK Standard Visitor and US B1/B2 application forms from a passport photo, checks supporting documents, has a human visa expert review every file and books the visa-centre appointment, with intake on the web or WhatsApp in Arabic and English and payment in EGP. It publishes an llms.txt and a prices-and-start-links page for AI assistants, but no public developer API.
image: https://www.veeza.ai/og-image.png?v=3
layout: provider
modified: '2026-12-24'
name: Veeza AI
nav: Providers
network: true
overview: 'Veeza AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Visa Services, Travel, Artificial Intelligence, Appointment Booking, and Tourist Visas.


  Veeza AI''s developer surface includes authentication, documentation, pricing, support, signup flow, and 19 more developer resources.'
plans:
- name: Veeza AI Plans Pricing
  plan_count: 5
  slug: veeza-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Veeza AI Rate Limits
  slug: veeza-ai-rate-limits
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    base: 25.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 70.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Veeza AI Authentication
  slug: veeza-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Veeza AI Domain Security
  slug: veeza-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Veeza AI Vulnerability Disclosure
  slug: veeza-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: veeza-ai
tags:
- Visa Services
- Travel
- Artificial Intelligence
- Appointment Booking
- Tourist Visas
- Egypt
website: https://veeza.ai
---
