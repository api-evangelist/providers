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
  href: https://artifacts.apis.io/buybox/hosts/buybox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buybox-hosts.yml
- group: other
  href: https://artifacts.apis.io/buybox/vendors/buybox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buybox-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.buybox.net/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.buybox.net/
- group: auth
  href: https://artifacts.apis.io/buybox/security/buybox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buybox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.buybox.net
coverage:
  checked: '2026-10-06'
  detail: The provider's support site (help.buybox.net) offers only HTML help pages with no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://help.buybox.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Buybox provides an omnichannel gift card solution for brands, enabling B2C and B2B gift card programs across Europe and beyond. Their platform offers integrated tools for distribution, analytics, and compliance, supporting multiple languages, currencies, and regulatory environments. The company emphasizes rapid international deployment, ROI guarantees, and deep integrations with major CMS, PSP, and POS systems, positioning itself as a strategic partner for brands seeking efficient customer acquisition through gift cards.
image: https://cdn.prod.website-files.com/64a2887a6c53ed8a34373381/64a7f202b6461b26dd727364_opengraph.png
layout: provider
modified: '2026-10-06'
name: Buybox
nav: Providers
network: true
overview: 'Buybox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gift Cards, B2B, Consumer, and Europe.


  Buybox''s developer surface includes engineering blog, documentation, and 4 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 2.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buybox/buybox-2026-11-03T123026.png
security:
- kind: domain-security
  name: Buybox Domain Security
  slug: buybox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buybox
tags:
- Company
- Gift Cards
- B2B
- Consumer
- Europe
website: https://www.buybox.net
---
