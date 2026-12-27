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
- description: Publica provides an API for its ebook shop allowing purchase of books with cryptocurrency. Documentation is available as PDF.
  name: Publica Ebook Shop API
  slug: publica-ebook-shop-api
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://publica.com/docs/cc-payments.pdf
- group: other
  href: https://artifacts.apis.io/publica/hosts/publica-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/publica-hosts.yml
- group: other
  href: https://artifacts.apis.io/publica/vendors/publica-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/publica-vendors.yml
- group: auth
  href: https://artifacts.apis.io/publica/security/publica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publica-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publica.com
- group: company
  title: ''
  type: Blog
  url: https://medium.com/publicaio
coverage:
  checked: '2026-12-20'
  detail: OpenAPI endpoint returned HTML page instead of a machine‑readable spec, and only PDF documentation is provided.
  evidence:
  - status: 200
    url: https://shop.publica.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Publica is a blockchain-based platform that enables authors to create, sell, and manage NFT book collectibles. It offers a peer‑to‑peer publishing marketplace where readers can purchase unique digital book tokens and instantly access the content via an e‑reader app. The service includes a web store, mobile apps for iOS and Android, and tools for authors to launch book ICOs, manage royalties, and integrate credit‑card payments.
image: https://publica.com/images/og-image.jpg
layout: provider
modified: '2026-12-20'
name: Publica
nav: Providers
network: true
overview: 'Publica is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Publishing, NFT, Books, and Marketplace.


  Publica''s developer surface includes documentation, engineering blog, and 4 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Publica Domain Security
  slug: publica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: publica
tags:
- Blockchain
- Publishing
- NFT
- Books
- Marketplace
website: https://publica.com
---
