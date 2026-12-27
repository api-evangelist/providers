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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/pawlisty-com/hosts/pawlisty-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pawlisty-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pawlisty-com/vendors/pawlisty-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pawlisty-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pawlisty.com/page/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pawlisty.com/page/privacy
- group: start
  title: ''
  type: Login
  url: https://pawlisty.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://pawlisty.com/blog
- group: auth
  href: https://artifacts.apis.io/pawlisty-com/security/pawlisty-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pawlisty-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pawlisty.com/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the API host despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.pawlisty.com/openapi.json
  - status: 0
    url: https://api.pawlisty.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PawListy is an online marketplace that connects pet buyers, sellers, and adopters across the United States. Users can browse verified listings for dogs, cats, birds, fish, reptiles, and small animals, communicate securely through the platform, and arrange safe in‑person transactions. The site also offers tools like breed identifiers, microchip lookups, and a blog with pet‑care advice, aiming to make pet commerce transparent and trustworthy.
image: https://pawlisty.com/storage/app/logo/thumbnails/1200x630-og-69d03bf5b6aaa-519563262652.jpg?v=1775254517
layout: provider
modified: '2026-11-20'
name: PawListy
nav: Providers
network: true
overview: 'PawListy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pets, Marketplace, Adoption, Buying, and Selling.


  PawListy''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 9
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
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
  name: PawListy Domain Security
  slug: pawlisty-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pawlisty-com
tags:
- Pets
- Marketplace
- Adoption
- Buying
- Selling
website: https://pawlisty.com/
---
