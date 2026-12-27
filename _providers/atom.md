---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST service for managing the customer (cliente) records behind Atom''s WhatsApp conversations. The provider knowledge base documents three operations: create or update a customer, retrieve the list of'
  name: Atom Customers API
  slug: customers
- description: REST service for sending pre-approved WhatsApp template messages from an account's official WhatsApp number. The documented send endpoint is POST /api/Template/SendMessage, taking templateId, phoneNum
  name: Atom WhatsApp Templates API
  slug: templates
artifact_total: 7
asyncapis:
- description: ''
  name: Atom Webhooks
  slug: atom-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://atomchat.io/
- group: docs
  title: ''
  type: Documentation
  url: https://soporte.atomchat.io/knowledge/api-de-clientes
- group: operate
  title: ''
  type: Support
  url: https://soporte.atomchat.io/
- group: company
  title: ''
  type: Blog
  url: https://atomchat.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://soporte.atomchat.io/knowledge/aprende-a-probar-tu-api-en-postman-y-configurarlas-en-las-peticiones-http-de-atom
- group: commercial
  title: ''
  type: Pricing
  url: https://atomchat.io/espanol/precio
- group: start
  title: ''
  type: Login
  url: https://app.atomchat.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atomchat.io/legal/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomchat.io/legal/politica-de-privacidad
- group: auth
  href: https://artifacts.apis.io/atom/authentication/atom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atom-authentication.yml
- group: auth
  href: https://artifacts.apis.io/atom/security/atom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atom/llms/atom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atom-llms.txt
- group: design
  href: https://artifacts.apis.io/atom/conventions/atom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atom-conventions.yml
- group: design
  href: https://artifacts.apis.io/atom/errors/atom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atom/lifecycle/atom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atom-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/atom/plans/atom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/atom/rate-limits/atom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atom-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/atom/conformance/atom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atom-conformance.yml
- group: design
  href: https://artifacts.apis.io/atom/asyncapi/atom-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/atom-webhooks.yml
- group: build
  href: https://artifacts.apis.io/atom/packages/atom-packages.yml
  title: ''
  type: Packages
  url: packages/atom-packages.yml
- group: commercial
  href: https://artifacts.apis.io/atom/terms/atom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atom/privacy/atom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atom/eligibility/atom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/atom/data-license/atom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atom-data-license.yml
created: '2026-07-17'
description: Atom (atomchat.io) is a Panama-based conversational-commerce platform whose multimodal AI Agents combine text, voice, image, and CRM data to run human-like WhatsApp conversations that qualify leads and close sales for businesses across Latin America. Founded in 2019 by Erick Holmann and Rene Mouynes and backed by Techstars and Mucker Capital, Atom connects WhatsApp click-to-chat ads to an AI agent that engages and qualifies prospects, then hands sales-ready leads to human reps. It exposes a Customers API and a WhatsApp template-message API, both authenticated with an account API key configured from the Atom admin panel.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atom.png
layout: provider
modified: '2026-08-14'
name: ATOM
nav: Providers
network: true
overview: 'ATOM is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, WhatsApp, Artificial Intelligence, and Conversational Commerce.


  The ATOM catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ATOM''s developer surface includes documentation, support, engineering blog, getting-started guide, pricing, authentication, and 18 more developer resources.'
plans:
- name: ATOM Plans Pricing
  plan_count: 4
  slug: atom-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: ATOM Rate Limits
  slug: atom-rate-limits
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 37.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.23
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - panama
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 37.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atom/atom-2026-07-25T201559.png
security:
- kind: authentication
  name: ATOM Authentication
  slug: atom-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ATOM Domain Security
  slug: atom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: atom
tags:
- Company
- Messaging
- WhatsApp
- Artificial Intelligence
- Conversational Commerce
- Chatbots
- Sales
- Lead Generation
- Customer Engagement
- Latin America
website: https://atomchat.io/
---
