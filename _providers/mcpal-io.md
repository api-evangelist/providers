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
- group: other
  href: https://artifacts.apis.io/mcpal-io/hosts/mcpal-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpal-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpal-io/vendors/mcpal-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpal-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mcpal-io/security/mcpal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpal.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpal.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpal.io/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpal.io/
coverage:
  checked: '2026-11-18'
  detail: OpenAPI spec endpoint https://api.mcpal.io/openapi.json returned HTTP 525 and no machine‑readable contract was found.
  evidence:
  - status: 525
    url: https://api.mcpal.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MCPal is a French SaaS platform that provides a Managed Compute Platform (MCP) gateway, handling OAuth, usage quotas, subscription billing, and secure relay of tool calls to publisher servers. It offers a waitlist, dashboard, and integrates with Stripe for payments, targeting developers who want to expose their AI or tool APIs without building authentication and billing infrastructure themselves. The service includes privacy safeguards, data deletion on request, and compliance with European regulations.
image: https://mcpal.io/opengraph-image.png?opengraph-image.0rogi0lq.y7bc.png
layout: provider
modified: '2026-11-18'
name: MCPal
nav: Providers
network: true
overview: 'MCPal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Authentication, OAuth, Metering, Subscription, and Payments.


  MCPal''s developer surface includes pricing and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpal-io/mcpal-io-2026-12-08T230424.png
security:
- kind: domain-security
  name: MCPal Domain Security
  slug: mcpal-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mcpal-io
tags:
- Authentication
- OAuth
- Metering
- Subscription
- Payments
website: https://mcpal.io/
---
