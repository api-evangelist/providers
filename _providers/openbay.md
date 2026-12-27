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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.openbay.com/feed/
- group: auth
  href: https://artifacts.apis.io/openbay/security/openbay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openbay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openbay.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.openbay.com/
- group: start
  title: ''
  type: Login
  url: https://app.openbay.com/
created: '2026-07-17'
description: Openbay is an award-winning online automotive service platform and marketplace that connects vehicle owners with local repair shops and service providers, offering upfront estimates, online booking, messaging, and payment. Its consumer marketplace lets drivers compare and book automotive repair and maintenance, while Openbay+ embeds that commerce into partner and OEM channels and Openbay Otis provides a SaaS platform for repair shops. Backed by a16z and GV, the company was added to the API Evangelist network as a portfolio lead; this pass found no publicly accessible self-serve developer API surface (the marketing site and consumer app are Cloudflare-protected and expose no real /.well-known documents or llms.txt).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openbay.png
layout: provider
modified: '2026-10-06'
name: Openbay
nav: Providers
network: true
overview: 'Openbay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Automotive Service, Auto Repair, and Marketplace.


  Openbay''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.78
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openbay/openbay-2026-08-07T190530.png
security:
- kind: domain-security
  name: Openbay Domain Security
  slug: openbay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openbay
tags:
- Company
- Automotive
- Automotive Service
- Auto Repair
- Marketplace
- Consumer
- Payments
- Software-as-a-Service
website: https://www.openbay.com/
---
