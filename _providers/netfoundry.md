---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NetFoundry API provides zero‑trust networking capabilities as documented in the developer reference.
  name: NetFoundry API
  slug: netfoundry-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/netfoundry/authentication/netfoundry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netfoundry-authentication.yml
- group: agent
  href: https://artifacts.apis.io/netfoundry/llms/netfoundry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netfoundry-llms.txt
- group: agent
  href: https://artifacts.apis.io/netfoundry/well-known/netfoundry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netfoundry-well-known.yml
- group: other
  href: https://artifacts.apis.io/netfoundry/hosts/netfoundry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netfoundry-hosts.yml
- group: other
  href: https://artifacts.apis.io/netfoundry/vendors/netfoundry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netfoundry-vendors.yml
- group: build
  href: https://artifacts.apis.io/netfoundry/packages/netfoundry-packages.yml
  title: ''
  type: SDKs
  url: packages/netfoundry-packages.yml
- group: build
  href: https://artifacts.apis.io/netfoundry/packages/netfoundry-packages.yml
  title: ''
  type: Packages
  url: packages/netfoundry-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://netfoundry.io/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netfoundry.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://netfoundry.io/company/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openziti
- group: start
  title: ''
  type: GettingStarted
  url: https://netfoundry.io/get-started/
- group: company
  title: ''
  type: Blog
  url: https://netfoundry.io/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.netfoundry.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.netfoundry.io/reference/
- group: auth
  href: https://artifacts.apis.io/netfoundry/security/netfoundry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netfoundry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netfoundry.io/
coverage:
  checked: '2026-12-16'
  detail: Developer documentation is public but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://developer.netfoundry.io/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: NetFoundry provides a zero‑trust overlay networking platform that enables secure, high‑performance connectivity for workloads, applications, and devices across any environment. Their solution leverages the open‑source OpenZiti project to create software‑defined networks that protect data in motion without relying on traditional VPNs. NetFoundry’s offerings include managed connectivity, micro‑segmentation, vulnerability cloaking, and AI‑driven security controls, serving enterprises, service providers, and developers seeking scalable, cloud‑native networking.
image: https://netfoundry.io/wp-content/uploads/2026/09/yoast-featured-social-2.jpg
layout: provider
modified: '2026-12-16'
name: NetFoundry
nav: Providers
network: true
overview: 'NetFoundry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Zero Trust, Networking, Cloud, and Security.


  NetFoundry''s developer surface includes authentication, support, getting-started guide, engineering blog, documentation, API reference, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 19.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NetFoundry Authentication
  slug: netfoundry-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NetFoundry Domain Security
  slug: netfoundry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netfoundry
tags:
- Company
- Zero Trust
- Networking
- Cloud
- Security
website: https://netfoundry.io/
---
