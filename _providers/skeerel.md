---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/skeerel/hosts/skeerel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skeerel-hosts.yml
- group: build
  href: https://artifacts.apis.io/skeerel/packages/skeerel-packages.yml
  title: ''
  type: SDKs
  url: packages/skeerel-packages.yml
- group: build
  href: https://artifacts.apis.io/skeerel/packages/skeerel-packages.yml
  title: ''
  type: Packages
  url: packages/skeerel-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArcanSecurity
coverage:
  checked: '2026-12-24'
  detail: skeerel.com has Cloudflare nameservers but no A record (connection fails), its last Wayback captures in 2026 are a JavaScript redirect to a parking /lander, and the ArcanSecurity SDK repos are archived with the Packagist package marked abandoned.
  evidence:
  - status: 0
    url: https://skeerel.com/
  - status: 0
    url: https://docs.skeerel.com/
  - status: 200
    url: https://github.com/ArcanSecurity
  - status: 200
    url: https://packagist.org/packages/arcansecurity/skeerel-php
  reason: defunct
  state: none
created: '2026-12-21'
description: 'Skeerel was a French express-checkout (one-click purchase) and passwordless-authentication service for e-commerce merchants, operated by ArcanSecurity, with a buyer mobile app, CMS modules (WooCommerce, among others) and PHP and Java client libraries for its API. It is defunct: skeerel.com no longer resolves (its 2026 archived captures only redirect to a parking lander), the docs host docs.skeerel.com is gone, its SDK repositories are archived and its WordPress plugin was closed at the author''s request.'
layout: provider
modified: '2026-12-24'
name: Skeerel
nav: Providers
network: true
overview: Skeerel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Checkout, E-Commerce, and Authentication.
random_paper: 27
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: skeerel
tags:
- Company
- Payments
- Checkout
- E-Commerce
- Authentication
- Defunct
---
