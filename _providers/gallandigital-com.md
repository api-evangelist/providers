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
- description: Marketplace API (no public documentation discovered)
  name: GallanDigital API
  slug: gallandigital-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gallandigital-com/hosts/gallandigital-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gallandigital-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/gallandigital-com/security/gallandigital-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gallandigital-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gallandigital.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gallandigital.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://gallandigital.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://gallandigital.com/become-a-contributor
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: timeout
    url: https://api.gallandigital.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GallanDigital is a curated marketplace of credentialed operational systems built by vetted, six-gate-screened contributors. Every operational system on GallanDigital passed a six-gate credential screen — templates and playbooks built by vetted Big-4, PE, and F500 operators. The platform offers vetted operators a trusted source of operational tools, ensuring compliance and security across industries.
image: https://gallandigital.com/logo/marks/primary-gold-on-dark.svg
layout: provider
modified: '2026-11-09'
name: GallanDigital
nav: Providers
network: true
overview: 'GallanDigital is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credentialing, Marketplace, and Security.


  GallanDigital''s developer surface includes documentation, pricing, getting-started guide, and 3 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gallandigital-com/gallandigital-com-2026-12-08T211332.png
security:
- kind: domain-security
  name: GallanDigital Domain Security
  slug: gallandigital-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gallandigital-com
tags:
- Company
- Credentialing
- Marketplace
- Security
website: https://gallandigital.com/
---
