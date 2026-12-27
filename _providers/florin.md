---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  type: Blog
  url: https://florin.inc/blog
- group: auth
  href: https://artifacts.apis.io/florin/security/florin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/florin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://florin.inc
created: '2026-07-17'
description: Florin is a San Francisco fintech startup building an integrated financial operating system for venture-backed companies. Rather than reselling another bank's infrastructure, Florin is building the underlying money-movement rails end to end so that funds settle in real time on a single ledger the company owns. The product combines business accounts, cards, payments, and treasury management into one invite-only membership aimed at startup founders who would otherwise stitch together half a dozen separate tools to hold, move, and grow their capital. Florin was founded in 2026 by Shaurya Aggarwal (CEO), Amol Pant (CTO), and Aydin Sorensen, and is a member of Y Combinator's Summer 2026 batch. At the time of this profile Florin operates a single marketing landing page with a waitlist and publishes no public API, developer documentation, or other developer-facing surface yet; this entry captures the company's identity and awaits a public API to enrich further.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/florin.png
layout: provider
modified: '2026-10-06'
name: Florin
nav: Providers
network: true
overview: 'Florin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking as a Service, Neobank, and Payments.


  Florin''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 10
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
    artifact_dirs: 5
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
  previous_composite: 2.8
  provenance: null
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
screenshot: https://apis.io/screenshots/florin/florin-2026-07-25T214820.png
security:
- kind: domain-security
  name: Florin Domain Security
  slug: florin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: florin
tags:
- Company
- Fintech
- Banking as a Service
- Neobank
- Payments
- Treasury
- Cards
- Startups
- Y Combinator
website: https://florin.inc
---
