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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint providing schema information for Mod Millennial Designs.
  name: Mod Millennial Designs GraphQL API
  slug: mod-millennial-designs-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/modmillennialdesigns-com/llms/modmillennialdesigns-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modmillennialdesigns-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/modmillennialdesigns-com/well-known/modmillennialdesigns-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modmillennialdesigns-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/modmillennialdesigns-com/hosts/modmillennialdesigns-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modmillennialdesigns-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/modmillennialdesigns-com/vendors/modmillennialdesigns-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modmillennialdesigns-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modmillennialdesigns.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modmillennialdesigns.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://modmillennialdesigns.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/modmillennialdesigns-com/security/modmillennialdesigns-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modmillennialdesigns-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modmillennialdesigns.com/
- group: operate
  title: ''
  type: Support
  url: https://modmillennialdesigns.com/pages/contact
created: '2026-11-19'
description: Mod Millennial Designs is a Dallas‑based fashion and design brand offering a curated collection of apparel, accessories, and home décor. The company showcases a wide range of themed collections such as Dollhouse, Victorian Romance, Rococo Bouquet, and Baja, blending contemporary style with nostalgic influences. Their online store provides detailed product pages, a style guide, and contact information, reflecting a boutique e‑commerce experience for fashion‑forward customers.
image: http://modmillennialdesigns.com/cdn/shop/files/horizontal_Logo_transparent_5f111c16-8fa9-47a9-ac14-d6c4f363eef3.png?v=1779306562
layout: provider
modified: '2026-11-19'
name: Mod Millennial Designs
nav: Providers
network: true
overview: 'Mod Millennial Designs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fashion, E-Commerce, Apparel, Home Décor, and Dallas.


  Mod Millennial Designs'' developer surface includes support and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.9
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
security:
- kind: domain-security
  name: Mod Millennial Designs Domain Security
  slug: modmillennialdesigns-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: modmillennialdesigns-com
tags:
- Fashion
- E-Commerce
- Apparel
- Home Décor
- Dallas
website: https://modmillennialdesigns.com/
---
