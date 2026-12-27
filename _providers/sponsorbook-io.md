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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sponsorbook provides a searchable database of YouTube sponsorships, allowing creators and brands to discover partnership opportunities.
  name: Sponsorbook API
  slug: sponsorbook-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sponsorbook-io/well-known/sponsorbook-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sponsorbook-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sponsorbook-io/hosts/sponsorbook-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sponsorbook-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sponsorbook-io/vendors/sponsorbook-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sponsorbook-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/sponsorbook-io/packages/sponsorbook-io-packages.yml
  title: ''
  type: SDKs
  url: packages/sponsorbook-io-packages.yml
- group: build
  href: https://artifacts.apis.io/sponsorbook-io/packages/sponsorbook-io-packages.yml
  title: ''
  type: Packages
  url: packages/sponsorbook-io-packages.yml
- group: start
  title: ''
  type: Login
  url: https://app.sponsorbook.io/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.sponsorbook.io/blog
- group: auth
  href: https://artifacts.apis.io/sponsorbook-io/security/sponsorbook-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sponsorbook-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sponsorbook.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sponsorbook.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sponsorbook.io/compare
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sponsorbook.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sponsorbook.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.sponsorbook.io/support
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found on any discovered host.
  evidence:
  - status: 404
    url: https://www.sponsorbook.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sponsorbook provides a searchable database of YouTube sponsorships, allowing creators and brands to discover partnership opportunities. The platform indexes over 350,000 sponsored videos, offering insights into brand‑creator relationships, sponsorship trends, and detailed video evidence. Users can explore sponsorships by brand, niche, or creator, and access tools for pitch preparation and market research.
image: https://www.sponsorbook.io/opengraph-image
layout: provider
modified: '2026-11-25'
name: Sponsorbook
nav: Providers
network: true
overview: 'Sponsorbook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, YouTube, Sponsorship, Database, and Marketing.


  Sponsorbook''s developer surface includes engineering blog, documentation, pricing, support, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sponsorbook Domain Security
  slug: sponsorbook-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sponsorbook-io
tags:
- Company
- YouTube
- Sponsorship
- Database
- Marketing
website: https://sponsorbook.io/
---
