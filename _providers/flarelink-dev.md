---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flarelink provides a backend platform with authentication, database, storage, and email APIs as documented.
  name: Flarelink API
  slug: flarelink-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/flarelink-dev/plans/flarelink-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flarelink-dev-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/flarelink-dev/authentication/flarelink-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flarelink-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/flarelink-dev/llms/flarelink-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flarelink-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/flarelink-dev/hosts/flarelink-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flarelink-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/flarelink-dev/vendors/flarelink-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flarelink-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/flarelink-dev/packages/flarelink-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/flarelink-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/flarelink-dev/packages/flarelink-dev-packages.yml
  title: ''
  type: Packages
  url: packages/flarelink-dev-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://flarelink.dev/trust
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flarelink-dev
- group: auth
  href: https://artifacts.apis.io/flarelink-dev/security/flarelink-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flarelink-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flarelink.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://flarelink.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://flarelink.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://flarelink.dev/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://flarelink.dev/pricing
- group: operate
  title: ''
  type: Changelog
  url: https://flarelink.dev/changelog
- group: operate
  title: ''
  type: Support
  url: https://flarelink.dev/contact
coverage:
  checked: '2026-12-25'
  detail: Documentation is public but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://flarelink.dev/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Flarelink provides a backend platform built on Cloudflare services, offering authentication, a D1 database, R2 object storage, and email capabilities. Users connect their own Cloudflare account, and Flarelink provisions and manages these services through a unified dashboard and SDK, ensuring data remains in the user’s account. The platform emphasizes verifiable source‑available workers, scoped API tokens, and a flat‑fee pricing model, positioning itself as an independent, self‑hosted alternative to traditional backend‑as‑a‑service solutions.
image: https://flarelink.dev/assets/flarelink-backend.png
layout: provider
modified: '2026-12-24'
name: Flarelink
nav: Providers
network: true
overview: 'Flarelink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Backend, Cloudflare, Authentication, Database, and Storage.


  Flarelink''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, changelog, support, and 10 more developer resources.'
plans:
- name: Flarelink Plans Pricing
  plan_count: 1
  slug: flarelink-dev-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 23.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 4.8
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flarelink Authentication
  slug: flarelink-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flarelink Domain Security
  slug: flarelink-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flarelink-dev
tags:
- Backend
- Cloudflare
- Authentication
- Database
- Storage
- Email
website: https://flarelink.dev/
---
