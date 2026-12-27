---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/tupelo/hosts/tupelo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tupelo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tupelo/vendors/tupelo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tupelo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tupelo/security/tupelo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tupelo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tupelosmb.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tupelosmb.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tupelosmb.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tupelosmb.com/terms-of-service.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tupelosmb.com/privacy-policy.html
coverage:
  checked: '2026-12-24'
  detail: Tupelo's site (www.tupelosmb.com) is a broker CRM and listings marketplace with no developer docs, API reference or integrations page (/docs, /integrations and /pricing all 404), robots.txt disallows its internal /api/ path, and its GitHub org tupelosmb holds no public repositories.
  evidence:
  - status: 200
    url: https://www.tupelosmb.com/
  - status: 404
    url: https://www.tupelosmb.com/docs
  - status: 404
    url: https://www.tupelosmb.com/integrations
  - status: 200
    url: https://api.github.com/orgs/tupelosmb/repos
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tupelo (Tupelo, Inc.) is a Y Combinator-backed CRM and marketplace platform built for buying and selling small businesses. Business brokers use it to manage listings, send NDAs, buyer profiles and CIMs through automations, share confidential data rooms, run targeted email campaigns, collect buyer and seller details with smart forms, gather e-signatures and produce automated valuations, while buyers browse a public marketplace of businesses for sale. Tupelo publishes no public API, developer documentation or machine-readable contract.
image: https://www.tupelosmb.com/tupelo.svg
layout: provider
modified: '2026-12-24'
name: Tupelo
nav: Providers
network: true
overview: 'Tupelo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Business Brokerage, Mergers and Acquisitions, and Marketplace.


  Tupelo''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Tupelo Plans Pricing
  plan_count: 0
  slug: tupelo-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Tupelo Rate Limits
  slug: tupelo-rate-limits
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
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
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tupelo Domain Security
  slug: tupelo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tupelo
tags:
- Company
- CRM
- Business Brokerage
- Mergers and Acquisitions
- Marketplace
- Small Business
- Data Rooms
website: https://tupelosmb.com/
---
