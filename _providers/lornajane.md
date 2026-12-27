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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lornajane/llms/lornajane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lornajane-llms.txt
- group: agent
  href: https://artifacts.apis.io/lornajane/well-known/lornajane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lornajane-well-known.yml
- group: other
  href: https://artifacts.apis.io/lornajane/hosts/lornajane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lornajane-hosts.yml
- group: other
  href: https://artifacts.apis.io/lornajane/vendors/lornajane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lornajane-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lornajane.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lornajane.com/policies/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.lornajane.com/
- group: auth
  href: https://artifacts.apis.io/lornajane/security/lornajane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lornajane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lornajane.com
coverage:
  checked: '2026-12-06'
  detail: Lornajane's developer docs are rendered via JavaScript and no machine‑readable OpenAPI or GraphQL spec was found.
  evidence:
  - status: 200
    url: https://www.lornajane.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Lornajane is an Australian activewear brand founded in 2000, offering women’s performance clothing, sports bras, leggings, and accessories. The company focuses on empowering women through high‑quality, stylish workout apparel and promotes a healthy lifestyle. Their online store provides worldwide shipping, and they maintain a strong social media presence, community events, and collaborations with fitness influencers.
image: http://www.lornajane.com/cdn/shop/files/meta-search-image.jpg?v=1795745997
layout: provider
modified: '2026-12-06'
name: Lornajane
nav: Providers
network: true
overview: 'Lornajane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Activewear, Fashion, E-Commerce, and Australia.


  Lornajane''s developer surface includes documentation and 8 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/lornajane/lornajane-2026-12-08T225336.png
security:
- kind: domain-security
  name: Lornajane Domain Security
  slug: lornajane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lornajane
tags:
- Company
- Activewear
- Fashion
- E-Commerce
- Australia
website: https://www.lornajane.com
---
