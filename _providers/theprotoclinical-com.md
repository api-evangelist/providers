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
- description: GraphQL API for ProtoClinical providing product and policy information.
  name: ProtoClinical GraphQL API
  slug: protoclinical-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/theprotoclinical-com/llms/theprotoclinical-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theprotoclinical-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theprotoclinical-com/well-known/theprotoclinical-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theprotoclinical-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theprotoclinical-com/hosts/theprotoclinical-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theprotoclinical-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theprotoclinical-com/vendors/theprotoclinical-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theprotoclinical-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theprotoclinical.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theprotoclinical.com/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/theprotoclinical-com/security/theprotoclinical-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theprotoclinical-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theprotoclinical.com/
created: '2026-11-26'
description: ProtoClinical is a Korean skincare brand offering authentic, clinically tested products sourced directly from manufacturers. The company emphasizes dermatologist‑reviewed formulas, free shipping on eligible orders, and a wide range of categories including cleansers, serums, moisturizers, sunscreens, and hair care. Operating from Seoul, ProtoClinical ships internationally and provides detailed product information and customer support through its website.
image: https://cdn.shopify.com/s/files/1/0990/2204/5470/files/site-lockup__symbol-plus-wordmark-dark__use-on-light-bg.png?v=1789674380
layout: provider
modified: '2026-11-26'
name: ProtoClinical
nav: Providers
network: true
overview: ProtoClinical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Korean, Skincare, Beauty, E-Commerce, and Health.
random_paper: 0
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 8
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
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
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
  name: ProtoClinical Domain Security
  slug: theprotoclinical-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: theprotoclinical-com
tags:
- Korean
- Skincare
- Beauty
- E-Commerce
- Health
website: https://theprotoclinical.com/
---
