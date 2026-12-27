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
  href: https://artifacts.apis.io/tajir/hosts/tajir-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tajir-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tajir/security/tajir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tajir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tajir.app
- group: company
  title: ''
  type: Blog
  url: https://www.tajir.app/blog
- group: company
  title: ''
  type: Careers
  url: https://www.tajir.app/careers
coverage:
  checked: '2026-12-24'
  detail: Tajir's site (sellers, buyers, careers, blog) describes a retailer ordering app with no developer, API or docs link, /api and /developers on www.tajir.app return 404, and its GitHub org tajir holds no public repositories.
  evidence:
  - status: 200
    url: https://www.tajir.app/sellers
  - status: 404
    url: https://www.tajir.app/developers
  - status: 404
    url: https://www.tajir.app/api
  - status: 200
    url: https://api.github.com/orgs/tajir/repos
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Tajir is a Pakistan-based, Y Combinator and Kleiner Perkins backed B2B e-commerce marketplace for informal mom-and-pop retail stores. Store owners order inventory (rice, beverages, home and personal care and more) from a single mobile app with transparent daily prices and free next-day delivery, while multinational and local brands use Tajir as software-powered distribution to reach stores without their own sales and logistics. Tajir publishes no public developer program or API.
image: https://cdn.umso.co/bzla41to3ao4/assets/go6zi7ng.png?w=1200&h=630&fit=crop
layout: provider
modified: '2026-12-24'
name: Tajir
nav: Providers
network: true
overview: 'Tajir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B Commerce, E-Commerce, Marketplace, and Retail.


  Tajir''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tajir Domain Security
  slug: tajir-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tajir
tags:
- Company
- B2B Commerce
- E-Commerce
- Marketplace
- Retail
- Distribution
- Pakistan
website: https://tajir.app
---
