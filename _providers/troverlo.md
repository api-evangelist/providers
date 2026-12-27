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
  href: https://artifacts.apis.io/troverlo/hosts/troverlo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/troverlo-hosts.yml
- group: other
  href: https://artifacts.apis.io/troverlo/vendors/troverlo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/troverlo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/troverlo/security/troverlo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/troverlo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://troverlo.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://troverlo.com/book-demo/
- group: operate
  title: ''
  type: Support
  url: https://support.troverlo.com/
- group: company
  title: ''
  type: Blog
  url: https://troverlo.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://troverlo.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://troverlo.com/privacy-policy/
coverage:
  checked: '2026-12-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing common spec URLs and the developer documentation.
  evidence:
  - status: 301
    url: https://troverlo.com/openapi.json
  - status: timeout
    url: https://api.troverlo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Troverlo provides real-time asset tracking solutions without the need for Wi‑Fi or additional software. Its Autonomo platform enables offline data collection, remote commands, and telemetry for devices across industries such as enterprise, education, healthcare, government, and industrial sectors. By configuring Wi‑Fi chips at the silicon level, Troverlo delivers scalable, connection‑less tracking that helps organizations reduce risk, improve inventory visibility, and achieve rapid ROI.
image: https://troverlo.com/wp-content/uploads/2025/08/Troverlo-Asset-Tracking-Platform.png
layout: provider
modified: '2026-12-23'
name: Troverlo
nav: Providers
network: true
overview: 'Troverlo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Asset Tracking, IoT, Offline Data, Enterprise, and Technology.


  Troverlo''s developer surface includes getting-started guide, support, engineering blog, and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Troverlo Domain Security
  slug: troverlo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: troverlo
tags:
- Asset Tracking
- IoT
- Offline Data
- Enterprise
- Technology
website: https://troverlo.com/
---
