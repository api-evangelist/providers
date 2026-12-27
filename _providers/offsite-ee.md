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
- description: 'HyreKit setup guide and documentation: rental products, the booking calendar, deposits, extensions, late fees, bookings, and the calendar feed.'
  name: HyreKit API
  slug: hyrekit-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/offsite-ee/changelog/offsite-ee-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/offsite-ee-changelog.yml
- group: agent
  href: https://artifacts.apis.io/offsite-ee/llms/offsite-ee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offsite-ee-llms.txt
- group: other
  href: https://artifacts.apis.io/offsite-ee/hosts/offsite-ee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/offsite-ee-hosts.yml
- group: other
  href: https://artifacts.apis.io/offsite-ee/vendors/offsite-ee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/offsite-ee-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://offsite.ee/hyrekit/support/
- group: docs
  title: ''
  type: Documentation
  url: https://offsite.ee/hyrekit/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://offsite.ee/hyrekit/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://offsite.ee/hyrekit/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/offsite-ee/security/offsite-ee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offsite-ee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offsite.ee/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offsite.ee/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offsite.ee/terms/
- group: auth
  title: ''
  type: Trust
  url: https://offsite.ee/trust/
- group: other
  title: ''
  type: DPP
  url: https://offsite.ee/dpp/
coverage:
  checked: '2026-11-19'
  detail: Documentation is available but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://offsite.ee/hyrekit/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Offsite OÜ provides AI‑run business services that integrate search, finance, SEO, and e‑commerce management into a single measured system. Operating worldwide, the company offers products such as HyreKit for Shopify rentals and WristWise, with a focus on data privacy, EU‑based hosting, and human‑oversight of AI decisions. The service suite is customizable and priced to scale with each client’s needs, emphasizing transparency and compliance.
image: https://offsite.ee/og-offsite-v3.jpg
layout: provider
modified: '2026-11-19'
name: Offsite OÜ
nav: Providers
network: true
overview: 'Offsite OÜ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Business Services, E-Commerce, SEO, and Privacy.


  Offsite OÜ''s developer surface includes changelog, support, documentation, getting-started guide, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 18.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Offsite OÜ Domain Security
  slug: offsite-ee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: offsite-ee
tags:
- Artificial Intelligence
- Business Services
- E-Commerce
- SEO
- Privacy
- Company
website: https://offsite.ee/
---
