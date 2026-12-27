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
  href: https://artifacts.apis.io/nzbget/hosts/nzbget-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nzbget-hosts.yml
- group: other
  href: https://artifacts.apis.io/nzbget/vendors/nzbget-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nzbget-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nzbget/security/nzbget-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nzbget-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nzbget.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nzbget.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://nzbget.com/documentation/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://nzbget.com/documentation/how-to-set-up-nzbget-quickstart-guide-for-beginners/
- group: operate
  title: ''
  type: Support
  url: https://nzbget.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nzbgetcom
coverage:
  checked: '2026-10-28'
  detail: The NZBGet API reference page lists RPC methods but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://nzbget.com/documentation/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: NZBGet is a fast, reliable, feature‑packed NZB downloader for Usenet that runs on Windows, macOS, Linux, NAS devices and Docker. It offers XML‑RPC, JSON‑RPC and JSON‑P‑RPC interfaces for programmatic control, enabling integration with third‑party tools and scripts.
image: https://nzbget.com/img/logo.svg
layout: provider
modified: '2026-10-28'
name: NZBGet
nav: Providers
network: true
overview: 'NZBGet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Usenet, Downloader, Cross-Platform, RPC, and Open Source.


  NZBGet''s developer surface includes documentation, API reference, getting-started guide, support, and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nzbget/nzbget-2026-11-03T140408.png
security:
- kind: domain-security
  name: NZBGet Domain Security
  slug: nzbget-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nzbget
tags:
- Usenet
- Downloader
- Cross-Platform
- RPC
- Open Source
website: https://nzbget.com/
---
