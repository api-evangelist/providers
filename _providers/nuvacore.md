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
- group: other
  href: https://artifacts.apis.io/nuvacore/hosts/nuvacore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuvacore-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuvacore/vendors/nuvacore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuvacore-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuvacore.ai/privacy-and-legal
- group: company
  title: ''
  type: Newsroom
  url: https://nuvacore.ai/news
- group: other
  title: ''
  type: Leadership
  url: https://nuvacore.ai/leadership
- group: auth
  href: https://artifacts.apis.io/nuvacore/security/nuvacore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuvacore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nuvacore.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://nuvacore.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nuvacore.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://nuvacore.ai/
- group: operate
  title: ''
  type: Support
  url: https://nuvacore.ai/contact
- group: other
  href: https://artifacts.apis.io/nuvacore/privacy/nuvacore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nuvacore-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's website and API host return no OpenAPI, AsyncAPI, GraphQL, or other contract files at common endpoints.
  evidence:
  - status: 0
    url: https://api.nuvacore.ai/openapi.json
  - status: 0
    url: https://api.nuvacore.ai/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: NUVACORE designs a new general‑purpose CPU core built from the ground up for the intensive, sustained workloads of modern AI infrastructure and agentic computing. The company focuses on delivering industry‑leading performance, power efficiency, and scalability for hyperscale data‑center environments, backed by a seasoned team and investors. It aims to redefine compute architecture for the AI era, offering innovative solutions across hardware, software, and system integration.
image: https://nuvacore.ai/og-default.png
layout: provider
modified: '2026-10-29'
name: NUVACORE
nav: Providers
network: true
overview: 'NUVACORE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, CPU, Hardware, and Infrastructure.


  NUVACORE''s developer surface includes documentation, getting-started guide, support, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 14.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nuvacore/nuvacore-2026-11-03T140355.png
security:
- kind: domain-security
  name: NUVACORE Domain Security
  slug: nuvacore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuvacore
tags:
- Company
- Artificial Intelligence
- CPU
- Hardware
- Infrastructure
website: https://www.nuvacore.ai/
---
