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
  title: ''
  type: Pricing
  url: https://menteo.ai
- group: commercial
  href: https://artifacts.apis.io/axamer/plans/axamer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axamer-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/axamer/security/axamer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axamer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://menteo.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://menteo.ai/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://menteo.ai/privacy-policy.html
- group: commercial
  href: https://artifacts.apis.io/axamer/terms/axamer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axamer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axamer/privacy/axamer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axamer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/axamer/eligibility/axamer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axamer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/axamer/ai-preferences/axamer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/axamer-ai-preferences.yml
created: '2026-07-17'
description: Axamer is the company behind Menteo (menteo.ai), an AI-agent platform for restaurants and restaurant chains, focused on Latin America. Menteo deploys a team of specialized AI agents for marketing (WhatsApp and email campaigns), 24/7 WhatsApp order taking, loyalty and rewards programs, and customer service, integrating with existing POS systems, delivery platforms, and messaging channels to unify customer data and automate marketing, sales, and retention. Plans start from $149 USD/month with no long-term contract. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network; as of this pass Menteo publishes a public marketing site with Terms of Service and Privacy Policy but no public developer portal, API reference, OpenAPI, or /.well-known discovery surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axamer.png
layout: provider
modified: '2026-07-18'
name: Axamer
nav: Providers
network: true
overview: 'Axamer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Restaurant, and Food Service.


  Axamer''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Axamer Plans Pricing
  plan_count: 2
  slug: axamer-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axamer/axamer-2026-07-25T202029.png
security:
- kind: domain-security
  name: Axamer Domain Security
  slug: axamer-domain-security
  summary_line: TLSv1.3
slug: axamer
tags:
- Company
- Artificial Intelligence
- AI Agents
- Restaurant
- Food Service
- Customer Engagement
- Loyalty
- Messaging
- WhatsApp
- Latin America
- Software-as-a-Service
website: https://menteo.ai
---
