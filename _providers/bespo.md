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
api_count: 1
apis:
- description: API for Bespo's e‑commerce platform providing product customization and order management.
  name: Bespo API
  slug: bespo-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bespo/hosts/bespo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bespo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bespo/security/bespo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bespo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bespo.co
- group: company
  title: ''
  type: Blog
  url: https://bespo.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bespo.co/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bespo.co/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/bespo/terms/bespo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bespo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bespo/privacy/bespo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bespo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bespo/eligibility/bespo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bespo-eligibility.yml
coverage:
  checked: '2026-09-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.bespo.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Bespo is an online retailer that offers bespoke, customizable products across fashion, home décor, and gifts. Customers can personalize items such as clothing, wall art, accessories, and homeware, creating unique, made‑to‑order pieces. The platform emphasizes design flexibility, high‑quality materials, a seamless shopping experience, and worldwide shipping, catering to both individual consumers and wholesale buyers seeking personalized merchandise.
image: https://bespo.co/wp-content/uploads/2026/04/bespo-featured.jpg
layout: provider
modified: '2026-09-27'
name: Bespo
nav: Providers
network: true
overview: 'Bespo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Custom Products, Personalised Gifts, Phone Accessories, and Wholesale.


  Bespo''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bespo/bespo-2026-10-11T101934.png
security:
- kind: domain-security
  name: Bespo Domain Security
  slug: bespo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bespo
tags:
- Custom Products
- Personalised Gifts
- Phone Accessories
- Wholesale
website: https://bespo.co
---
