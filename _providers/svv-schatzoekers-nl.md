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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Shopify Storefront GraphQL API used by the SVV‑Schatzoekers online store. Provides product, cart and checkout operations.
  name: Storefront GraphQL API
  slug: storefront-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/svv-schatzoekers-nl/llms/svv-schatzoekers-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/svv-schatzoekers-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/svv-schatzoekers-nl/well-known/svv-schatzoekers-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/svv-schatzoekers-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/svv-schatzoekers-nl/hosts/svv-schatzoekers-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svv-schatzoekers-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/svv-schatzoekers-nl/vendors/svv-schatzoekers-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/svv-schatzoekers-nl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://svv-schatzoekers.nl/policies/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://svv-schatzoekers.nl/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/svv-schatzoekers-nl/security/svv-schatzoekers-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svv-schatzoekers-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svv-schatzoekers.nl/
created: '2026-11-25'
description: SVV‑Schatzoekers is a Dutch online retailer specializing in anime‑themed figures, Funko Pop! collectibles and related merchandise. The store offers a wide range of products across multiple fandoms, including Star Wars, Marvel, Harry Potter, and popular anime series. Customers can browse collections, view detailed product pages, and purchase items with free shipping on orders over €95 within the Netherlands. The website features a Discord community, Instagram integration, and a responsive shopping cart for a seamless buying experience.
image: http://svv-schatzoekers.nl/cdn/shop/files/SVV-schatzoekers-1200x628.png?v=1792566532
layout: provider
modified: '2026-11-25'
name: SVV-Schatzoekers
nav: Providers
network: true
overview: SVV-Schatzoekers is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Anime, and Collectibles.
random_paper: 1
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SVV-Schatzoekers Domain Security
  slug: svv-schatzoekers-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: svv-schatzoekers-nl
tags:
- Company
- Retail
- E-Commerce
- Anime
- Collectibles
- Netherlands
website: https://svv-schatzoekers.nl/
---
