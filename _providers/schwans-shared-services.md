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
  href: https://artifacts.apis.io/schwans-shared-services/hosts/schwans-shared-services-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schwans-shared-services-hosts.yml
- group: other
  href: https://artifacts.apis.io/schwans-shared-services/vendors/schwans-shared-services-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schwans-shared-services-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.schwanscompany.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://www.schwanscompany.com/leadership/
- group: auth
  href: https://artifacts.apis.io/schwans-shared-services/security/schwans-shared-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schwans-shared-services-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.schwanscompany.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.schwanscompany.com/about-us/
- group: company
  title: ''
  type: Careers
  url: https://www.schwansjobs.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.schwanscompany.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.schwanscompany.com/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.schwanscompany.com/terms-of-use/
- group: start
  title: ''
  type: SupplierPortal
  url: https://www.schwanscompany.com/welcome-suppliers/
- group: company
  title: ''
  type: Blog
  url: https://www.schwanscompany.com/schwan-blog/
- group: docs
  title: ''
  type: Documentation
  url: https://www.schwanscompany.com/our-company/
coverage:
  checked: '2026-12-14'
  detail: The provider’s website offers documentation but no publicly accessible OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.schwanscompany.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Schwan’s Shared Services, LLC is a U.S.-based food manufacturing and services company that produces a wide range of branded and private‑label food products for retail, foodservice, and ethnic markets. The company emphasizes quality, sustainability, and innovation, operating facilities across the United States and supporting a network of suppliers and partners. It provides corporate information, career opportunities, and supplier portals through its web presence.
layout: provider
modified: '2026-12-14'
name: Schwans Shared Services
nav: Providers
network: true
overview: 'Schwans Shared Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Manufacturing, Services, and Supplier.


  Schwans Shared Services'' developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Schwans Shared Services Domain Security
  slug: schwans-shared-services-domain-security
  summary_line: TLSv1.3
slug: schwans-shared-services
tags:
- Company
- Food
- Manufacturing
- Services
- Supplier
website: https://www.schwanscompany.com
---
