---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.petcircle.com.au/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PawsForLife
- group: operate
  title: ''
  type: Support
  url: https://www.petcircle.com.au/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.petcircle.com.au/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.petcircle.com.au/privacy
- group: build
  href: https://artifacts.apis.io/pet-circle/packages/pet-circle-packages.yml
  title: ''
  type: Packages
  url: packages/pet-circle-packages.yml
- group: commercial
  href: https://artifacts.apis.io/pet-circle/plans/pet-circle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pet-circle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pet-circle/rate-limits/pet-circle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pet-circle-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/pet-circle/llms/pet-circle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pet-circle-llms.txt
- group: auth
  href: https://artifacts.apis.io/pet-circle/security/pet-circle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pet-circle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pet-circle/terms/pet-circle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pet-circle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pet-circle/privacy/pet-circle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pet-circle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pet-circle/eligibility/pet-circle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pet-circle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pet-circle/ai-preferences/pet-circle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pet-circle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pet-circle/data-license/pet-circle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pet-circle-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Pet Circle runs a headless commerce stack (commercetools + Vue Storefront/Alokai on Vercel) entirely for its own consumer storefront — no api., developer. or docs. subdomain resolves in DNS, every /.well-known/ path on www.petcircle.com.au returns a real 404, and the only first-party code it has ever published is two single-release internal npm libraries from January 2024; partner integration is arranged out of band via EDI and affiliate networks rather than a developer program.
  evidence:
  - status: 404
    url: https://www.petcircle.com.au/.well-known/api-catalog
  - status: 404
    url: https://www.petcircle.com.au/.well-known/agent-card.json
  - status: 404
    url: https://www.petcircle.com.au/.well-known/security.txt
  - status: 0
    url: https://api.petcircle.com.au/openapi.json
  - status: 429
    url: https://www.petcircle.com.au/robots.txt
  - status: 200
    url: https://github.com/PawsForLife
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Pet Circle is Australia''s largest online pet-supplies retailer, selling pet food, flea and worming treatments, toys, bedding and prescription veterinary products direct to consumers across Australia. Founded in mid-2011 in Sydney by Mike Frizell and James Edwards as Paws for Life and rebranded to Pet Circle in early 2014, the company reached unicorn status with a valuation above AU$1 billion after a $125 million Series C in December 2021, and extended into adjacent lines with Pet Circle Pharmacy (petcirclepharma.com.au) and Pet Circle Insurance (petcircleinsurance.com.au, launched May 2023). Its storefront is a headless commerce stack — a commercetools back end fronted by a Vue Storefront / Alokai layer on Vercel, with Google Cloud Functions gluing SaaS services together — but Pet Circle operates that architecture internally: it publishes no public developer portal, no API reference, and no machine-readable API contract. Trading-partner integration is handled out of band through
  EDI, and consumer-side partner traffic runs through third-party affiliate networks rather than a first-party API program.'
image: https://avatars.githubusercontent.com/u/5011331?v=4
layout: provider
modified: '2026-08-26'
name: Pet Circle
nav: Providers
network: true
overview: 'Pet Circle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Pets, and Consumer.


  Pet Circle''s developer surface includes support and 14 more developer resources.'
plans:
- name: Pet Circle Plans Pricing
  plan_count: 0
  slug: pet-circle-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Pet Circle Rate Limits
  slug: pet-circle-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pet Circle Domain Security
  slug: pet-circle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pet-circle
tags:
- Company
- Retail
- E-Commerce
- Pets
- Consumer
- Australia
- Direct to Consumer
- Pet Supplies
- Headless Commerce
website: https://www.petcircle.com.au/
---
