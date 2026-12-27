---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for shop.offlineprotocol.com providing product and order data.
  name: Offline Protocol Shop API
  slug: offline-protocol-shop-api
- baseURL: https://api.offlineprotocol.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'offlineprotocol-com API as documented publicly: 30 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: offlineprotocol-com API
  slug: offlineprotocol-com-api
artifact_total: 14
asyncapis:
- description: ''
  name: Offlineprotocol Com Webhooks
  slug: offlineprotocol-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/offlineprotocol-com/mcp/offlineprotocol-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/offlineprotocol-com-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/offlineprotocol-com/plans/offlineprotocol-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/offlineprotocol-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/offlineprotocol-com/rules/offlineprotocol-com-rules.yml
  title: ''
  type: Spectral
  url: rules/offlineprotocol-com-rules.yml
- group: design
  href: https://artifacts.apis.io/offlineprotocol-com/json-ld/offlineprotocol-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/offlineprotocol-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/offlineprotocol-com/vocabulary/offlineprotocol-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/offlineprotocol-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/offlineprotocol-com/asyncapi/offlineprotocol-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/offlineprotocol-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/offlineprotocol-com/data-model/offlineprotocol-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/offlineprotocol-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/offlineprotocol-com/changelog/offlineprotocol-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/offlineprotocol-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/offlineprotocol-com/conformance/offlineprotocol-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/offlineprotocol-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/offlineprotocol-com/llms/offlineprotocol-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offlineprotocol-com-llms.txt
- group: other
  href: https://artifacts.apis.io/offlineprotocol-com/a2a/offlineprotocol-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/offlineprotocol-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/offlineprotocol-com/well-known/offlineprotocol-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/offlineprotocol-com-security.txt
- group: auth
  href: https://artifacts.apis.io/offlineprotocol-com/well-known/offlineprotocol-com-offlineprotocol-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/offlineprotocol-com-offlineprotocol-security.txt
- group: agent
  href: https://artifacts.apis.io/offlineprotocol-com/well-known/offlineprotocol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/offlineprotocol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/offlineprotocol-com/hosts/offlineprotocol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/offlineprotocol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/offlineprotocol-com/vendors/offlineprotocol-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/offlineprotocol-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/offlineprotocol-com/packages/offlineprotocol-com-packages.yml
  title: ''
  type: Packages
  url: packages/offlineprotocol-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.offlineprotocol.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.offlineprotocol.com/
- group: auth
  title: ''
  type: Security
  url: https://www.offlineprotocol.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.offlineprotocol.com/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://www.offlineprotocol.com/learning/sdks
- group: operate
  title: ''
  type: Roadmap
  url: https://www.offlineprotocol.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.offlineprotocol.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.offlineprotocol.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Offline-Protocol
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.offlineprotocol.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.offlineprotocol.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.offlineprotocol.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.offlineprotocol.com/guides/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.offlineprotocol.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.offlineprotocol.com/docs/
- group: auth
  href: https://artifacts.apis.io/offlineprotocol-com/security/offlineprotocol-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/offlineprotocol-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/offlineprotocol-com/security/offlineprotocol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offlineprotocol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offlineprotocol.com/
- group: commercial
  href: https://artifacts.apis.io/offlineprotocol-com/terms/offlineprotocol-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/offlineprotocol-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/offlineprotocol-com/privacy/offlineprotocol-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/offlineprotocol-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/offlineprotocol-com/eligibility/offlineprotocol-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/offlineprotocol-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/offlineprotocol-com/data-license/offlineprotocol-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/offlineprotocol-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/offline-protocol/offline-protocol-agent-plugins
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://shop.offlineprotocol.com/api/graphql
  - status: null
    url: https://shop.offlineprotocol.com/api/mcp
  - status: 401
    url: https://mcp.offlineprotocol.com/mcp
  - status: 200
    url: https://offlineprotocol.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Offline Protocol provides a resilient coordination layer for physical systems, enabling devices, machines, and agents to stay authenticated, synchronized, and operational even when the cloud is unreachable. It supports mesh networking, local gateways, and multiple transport protocols, offering SDKs across many languages and platforms for robust offline-first applications.
image: https://www.offlineprotocol.com/assets/share/home.571368884c.png
json_schemas:
- name: GetApiV1ProfilesResponse
  property_count: 2
  slug: offlineprotocol-com-get-api-v1-profiles-response
- name: GetConnectionsUsernameResponse
  property_count: 7
  slug: offlineprotocol-com-get-connections-username-response
- name: GetProfilesResponse
  property_count: 29
  slug: offlineprotocol-com-get-profiles-response
- name: GetProfilesUsernameResponse
  property_count: 32
  slug: offlineprotocol-com-get-profiles-username-response
- name: PostApiV1ProfilesResponse
  property_count: 2
  slug: offlineprotocol-com-post-api-v1-profiles-response
- name: PostConnectionsResponse
  property_count: 8
  slug: offlineprotocol-com-post-connections-response
jsonld:
- class_count: 36
  name: Offlineprotocol Com Context
  property_count: 67
  slug: offlineprotocol-com-context
layout: provider
modified: '2026-10-30'
name: offlineprotocol-com
nav: Providers
network: true
overview: 'offlineprotocol-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coordination, Offline-First, Mesh Networking, and IoT.


  The offlineprotocol-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  offlineprotocol-com''s developer surface includes changelog, sandbox, pricing, engineering blog, getting-started guide, documentation, API reference, and 33 more developer resources.'
plans:
- name: offlineprotocol-com Plans Pricing
  plan_count: 3
  slug: offlineprotocol-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: offlineprotocol-com API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: offlineprotocol-com-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 52.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.73
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/offlineprotocol-com/offlineprotocol-com-2026-11-03T140452.png
security:
- kind: domain-security
  name: offlineprotocol-com Domain Security
  slug: offlineprotocol-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: offlineprotocol-com Vulnerability Disclosure
  slug: offlineprotocol-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: offlineprotocol-com
tags:
- Company
- Coordination
- Offline-First
- Mesh Networking
- IoT
website: https://offlineprotocol.com/
---
