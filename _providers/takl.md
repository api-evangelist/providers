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
- description: Takl provides on‑demand home services platform; API documentation is referenced on the website but no machine‑readable spec is available.
  name: Takl API
  slug: takl-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/takl/hosts/takl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/takl-hosts.yml
- group: other
  href: https://artifacts.apis.io/takl/vendors/takl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/takl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://takl.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://takl.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://takl.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://api.takl.com/users/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://takl.com/whats-new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/takl/security/takl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/takl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://takl.com/
coverage:
  checked: '2026-12-23'
  detail: Provider's documentation pages are reachable but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://takl.com/whats-new
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Takl provides on‑demand home services through a digital platform connecting customers with vetted local professionals for tasks such as handyman repairs, cleaning, assembly, lawn care, moving, and more. Users can request services via the web or mobile app, receive transparent pricing, and pay through the platform. The company emphasizes quick response times, quality guarantees, and a marketplace model that supports both consumers and service providers.
image: https://takl.com/og-share-image.png
layout: provider
modified: '2026-12-22'
name: Takl
nav: Providers
network: true
overview: 'Takl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Home Services, On-Demand, Marketplace, and Consumer.


  Takl''s developer surface includes support, changelog, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Takl Domain Security
  slug: takl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: takl
tags:
- Home Services
- On-Demand
- Marketplace
- Consumer
website: https://takl.com/
---
