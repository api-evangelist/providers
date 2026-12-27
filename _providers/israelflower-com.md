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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Israel Flower flower delivery service.
  name: Israel Flower API
  slug: israel-flower
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/israelflower-com/llms/israelflower-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/israelflower-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/israelflower-com/mcp/israelflower-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/israelflower-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/israelflower-com/well-known/israelflower-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/israelflower-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/israelflower-com/hosts/israelflower-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/israelflower-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/israelflower-com/vendors/israelflower-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/israelflower-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://israelflower.com/guides/lilac-in-israel
- group: auth
  href: https://artifacts.apis.io/israelflower-com/security/israelflower-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/israelflower-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://israelflower.com/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://israelflower.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://israelflower.com/privacy
- group: operate
  title: ''
  type: Contact
  url: mailto:ceo@israelflower.com
coverage:
  checked: '2026-11-12'
  detail: Documentation pages exist but provide no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://israelflower.com/guides/lilac-in-israel
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Israel Flower is an online flower delivery service based in Israel, offering a wide range of bouquets and floral arrangements for various occasions such as birthdays, holidays, and celebrations. Customers can order online, choose from curated collections, and have fresh flowers delivered across the country, with options for same‑day service and payment in US dollars.
image: https://israelflower.com/opengraph-image-gmgyty?f7650e3304e81df7
layout: provider
mcp_servers:
- description: Remote MCP server at israelflower.com.
  name: Israel Flower MCP Server
  slug: israelflower-com-mcp-yml
modified: '2026-11-12'
name: Israel Flower
nav: Providers
network: true
overview: 'Israel Flower is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Flowers, Delivery, Israel, and Online Shopping.


  Israel Flower''s developer surface includes documentation and 10 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/israelflower-com/israelflower-com-2026-12-08T221404.png
security:
- kind: domain-security
  name: Israel Flower Domain Security
  slug: israelflower-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: israelflower-com
tags:
- E-Commerce
- Flowers
- Delivery
- Israel
- Online Shopping
website: https://israelflower.com/
---
