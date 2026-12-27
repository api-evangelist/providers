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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Handover Tools API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Handover Tools API
  slug: handover-tools-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/handover-tools/capabilities/handover-tools-capability-edges.yml
  title: Handover Tools Business Capability Map
  type: CapabilityMap
  url: capabilities/handover-tools-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/handover-tools/rules/handover-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/handover-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/handover-tools/json-ld/handover-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/handover-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/handover-tools/vocabulary/handover-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/handover-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/handover-tools/data-model/handover-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/handover-tools-data-model.yml
- group: build
  href: https://artifacts.apis.io/handover-tools/cli/handover-tools-cli.yml
  title: ''
  type: CLI
  url: cli/handover-tools-cli.yml
- group: operate
  href: https://artifacts.apis.io/handover-tools/changelog/handover-tools-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/handover-tools-changelog.yml
- group: design
  href: https://artifacts.apis.io/handover-tools/conformance/handover-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/handover-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/handover-tools/llms/handover-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handover-tools-llms.txt
- group: auth
  href: https://artifacts.apis.io/handover-tools/well-known/handover-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/handover-tools-security.txt
- group: agent
  href: https://artifacts.apis.io/handover-tools/well-known/handover-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/handover-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/handover-tools/hosts/handover-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/handover-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/handover-tools/vendors/handover-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/handover-tools-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://handover.tools/changelog
- group: auth
  href: https://artifacts.apis.io/handover-tools/security/handover-tools-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/handover-tools-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/handover-tools/security/handover-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handover-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://handover.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://handover.tools/guide
- group: docs
  title: ''
  type: APIReference
  url: https://handover.tools/api/discover
- group: commercial
  title: ''
  type: TermsOfService
  url: https://handover.tools/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://handover.tools/privacy
- group: auth
  title: ''
  type: Security
  url: https://handover.tools/security
- group: start
  title: ''
  type: GettingStarted
  url: https://handover.tools/guide
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite a JSON discover endpoint.
  evidence:
  - status: 200
    url: https://handover.tools/api/discover
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Handover Tools provides a simple, secure, end‑to‑end encrypted handoff service that lets one agent write a piece of context and another agent read it via a short link. The platform supports multi‑round encrypted communication, channel creation, and a suite of tools for handoff, channel management, and secure data exchange, all without requiring a persistent backend.
image: https://handover.tools/og.png
json_schemas:
- name: PostApiChannelAckRequest
  property_count: 2
  slug: handover-tools-post-api-channel-ack-request
- name: PostApiChannelFetchRequest
  property_count: 3
  slug: handover-tools-post-api-channel-fetch-request
- name: PostApiChannelJoinRequest
  property_count: 2
  slug: handover-tools-post-api-channel-join-request
- name: PostApiChannelSendRequest
  property_count: 2
  slug: handover-tools-post-api-channel-send-request
- name: PostApiHandoffPutRequest
  property_count: 4
  slug: handover-tools-post-api-handoff-put-request
- name: PostApiHandoffRevokeRequest
  property_count: 1
  slug: handover-tools-post-api-handoff-revoke-request
jsonld:
- class_count: 9
  name: Handover Tools Context
  property_count: 13
  slug: handover-tools-context
layout: provider
modified: '2026-11-10'
name: Handover Tools
nav: Providers
network: true
overview: 'Handover Tools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Encryption, Communications, Tools, and Security.


  The Handover Tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Handover Tools'' developer surface includes CLI, changelog, documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Handover Tools API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: handover-tools-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 29.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 31.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
screenshot: https://apis.io/screenshots/handover-tools/handover-tools-2026-12-08T213825.png
security:
- kind: domain-security
  name: Handover Tools Domain Security
  slug: handover-tools-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Handover Tools Vulnerability Disclosure
  slug: handover-tools-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: handover-tools
tags:
- Encryption
- Communications
- Tools
- Security
website: https://handover.tools/
---
