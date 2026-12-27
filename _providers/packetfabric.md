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
    agent_card: conformant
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: PacketFabric provides a developer API documented at https://docs.packetfabric.com/reference/.
  name: PacketFabric API
  slug: packetfabric-api
- baseURL: https://api.packetfabric.com
  baseurl_source: declared
  description: PacketFabric core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: PacketFabric core API
  slug: core-api
- baseURL: https://api.packetfabric.com
  baseurl_source: declared
  description: PacketFabric examples API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: PacketFabric examples API
  slug: examples-api
- baseURL: https://api.packetfabric.com
  baseurl_source: declared
  description: PacketFabric v2 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: PacketFabric v2 API
  slug: v2-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/packetfabric/rules/packetfabric-rules.yml
  title: ''
  type: Spectral
  url: rules/packetfabric-rules.yml
- group: design
  href: https://artifacts.apis.io/packetfabric/json-ld/packetfabric-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/packetfabric-context.jsonld
- group: design
  href: https://artifacts.apis.io/packetfabric/vocabulary/packetfabric-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/packetfabric-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/packetfabric/data-model/packetfabric-data-model.yml
  title: ''
  type: DataModel
  url: data-model/packetfabric-data-model.yml
- group: operate
  href: https://artifacts.apis.io/packetfabric/changelog/packetfabric-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/packetfabric-changelog.yml
- group: auth
  href: https://artifacts.apis.io/packetfabric/authentication/packetfabric-authentication.yml
  title: ''
  type: Authentication
  url: authentication/packetfabric-authentication.yml
- group: design
  href: https://artifacts.apis.io/packetfabric/conformance/packetfabric-conformance.yml
  title: ''
  type: Conformance
  url: conformance/packetfabric-conformance.yml
- group: agent
  href: https://artifacts.apis.io/packetfabric/llms/packetfabric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/packetfabric-llms.txt
- group: other
  href: https://artifacts.apis.io/packetfabric/a2a/packetfabric-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/packetfabric-a2a.yml
- group: agent
  href: https://artifacts.apis.io/packetfabric/well-known/packetfabric-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/packetfabric-well-known.yml
- group: other
  href: https://artifacts.apis.io/packetfabric/hosts/packetfabric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/packetfabric-hosts.yml
- group: other
  href: https://artifacts.apis.io/packetfabric/vendors/packetfabric-vendors.yml
  title: ''
  type: Vendors
  url: vendors/packetfabric-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://packetfabric.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.packetfabric.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://packetfabric.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://packetfabric.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://packetfabric.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.packetfabric.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.packetfabric.com/releases/
- group: company
  title: ''
  type: Blog
  url: https://packetfabric.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.packetfabric.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.packetfabric.com/intro/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.packetfabric.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PacketFabric
- group: auth
  href: https://artifacts.apis.io/packetfabric/security/packetfabric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packetfabric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://packetfabric.com/
created: '2026-12-18'
description: PacketFabric provides a high-performance, software-defined network fabric that enables enterprises and service providers to quickly provision and manage secure, low-latency connections across data centers, cloud providers, and on‑premises environments. Their platform offers automated provisioning, real‑time monitoring, and flexible pricing, supporting use cases such as hybrid‑cloud connectivity, AI/ML workloads, and disaster recovery. With a focus on scalability and reliability, PacketFabric helps customers build resilient network architectures in minutes, without the complexity of traditional MPLS or leased lines.
image: https://packetfabric.com/wp-content/uploads/logo-for-preview-image-2.png
json_schemas:
- name: GetV2ServicesRequestsResponse
  property_count: 11
  slug: packetfabric-get-v2-services-requests-response
- name: GetV21LocationsResponse
  property_count: 6
  slug: packetfabric-get-v21-locations-response
- name: PostV2ContactsRequest
  property_count: 7
  slug: packetfabric-post-v2-contacts-request
jsonld:
- class_count: 3
  name: Packetfabric Context
  property_count: 24
  slug: packetfabric-context
layout: provider
modified: '2026-12-18'
name: PacketFabric
nav: Providers
network: true
overview: 'PacketFabric is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including core API, examples API, v2 API, and 1 more. Tagged areas include Company, Networking, Cloud, and Infrastructure.


  The PacketFabric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PacketFabric''s developer surface includes changelog, authentication, support, pricing, engineering blog, API reference, getting-started guide, and 19 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: PacketFabric API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: packetfabric-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 34.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 25.7
    developer_ergonomics: 55.8
    discoverability: 62.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PacketFabric Authentication
  slug: packetfabric-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PacketFabric Domain Security
  slug: packetfabric-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: packetfabric
tags:
- Company
- Networking
- Cloud
- Infrastructure
website: https://packetfabric.com/
---
