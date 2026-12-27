---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Blassa Inc Webhooks
  slug: blassa-inc-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/blassa-inc/security/blassa-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blassa-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blassa.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://blassa.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://blassa.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://blassa.readme.io/reference/about-blassa
- group: start
  title: ''
  type: SignUp
  url: https://business.blassa.io
- group: commercial
  title: ''
  type: Pricing
  url: https://blassa.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://blassa.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blassa.io/privacy
- group: auth
  href: https://artifacts.apis.io/blassa-inc/authentication/blassa-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blassa-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/blassa-inc/asyncapi/blassa-inc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blassa-inc-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/blassa-inc/well-known/blassa-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blassa-inc-well-known.yml
- group: agent
  href: https://artifacts.apis.io/blassa-inc/llms/blassa-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blassa-inc-llms.txt
- group: other
  href: https://artifacts.apis.io/blassa-inc/privacy/blassa-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blassa-inc-privacy-policy.yml
created: '2026-07-17'
description: Blassa is an AI-powered location intelligence and geocoding platform built for the informal addressing systems common across the Middle East and Africa (MEA), where up to 40% of deliveries fail on the first attempt. The Blassa API turns ambiguous location descriptions and photos into precise coordinates and structured, verified addresses, offering forward and reverse geocoding, multi-language address autocomplete (Arabic, French, and local languages), address validation with deliverability scoring, and photo-to-location conversion. It targets logistics, e-commerce, and last-mile delivery companies looking to cut failed deliveries and improve checkout conversion. Founded in 2021 and backed by 500 Global and the Sanabil Accelerator, Blassa exposes its capabilities through a credit-metered REST API with free, Pro, and Enterprise plans, an API-key auth model, webhook support, and a hosted developer portal.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/7t37Ke0rqPPrjfKJWKCzuL6xo1r2/social-images/social-1770386874845-Logo.png
layout: provider
modified: '2026-07-18'
name: Blassa
nav: Providers
network: true
overview: 'Blassa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Location Intelligence, Geocoding, Address Verification, and Maps.


  The Blassa catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Blassa''s developer surface includes documentation, API reference, signup flow, pricing, engineering blog, authentication, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 23.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - middle-east
  previous_composite: 22.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blassa-inc/blassa-inc-2026-07-25T203300.png
security:
- kind: authentication
  name: Blassa Authentication
  slug: blassa-inc-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Blassa Domain Security
  slug: blassa-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blassa-inc
tags:
- Company
- Location Intelligence
- Geocoding
- Address Verification
- Maps
- Logistics
- Last Mile Delivery
- E-Commerce
- Middle East
- Africa
website: https://blassa.io
---
