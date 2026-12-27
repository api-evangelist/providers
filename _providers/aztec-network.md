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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 17.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://install.aztec.network
  baseurl_source: declared
  description: The Aztec Network API API from Aztec Network — 2 operation(s) for aztec network api.
  name: Aztec Network Aztec Network API
  slug: aztec-network-aztec-network-api-api
- baseURL: https://install.aztec.network
  baseurl_source: declared
  description: The Status API from Aztec Network — 1 operation(s) for status.
  name: Aztec Network Status API
  slug: aztec-network-status-api
artifact_total: 7
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aztec.network/developers/getting_started_on_local_network
- group: design
  href: https://artifacts.apis.io/aztec-network/rules/aztec-network-rules.yml
  title: ''
  type: Spectral
  url: rules/aztec-network-rules.yml
- group: design
  href: https://artifacts.apis.io/aztec-network/json-ld/aztec-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aztec-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/aztec-network/vocabulary/aztec-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aztec-network-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aztec-network/data-model/aztec-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aztec-network-data-model.yml
- group: operate
  href: https://artifacts.apis.io/aztec-network/changelog/aztec-network-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aztec-network-changelog.yml
- group: design
  href: https://artifacts.apis.io/aztec-network/conformance/aztec-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aztec-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aztec-network/llms/aztec-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aztec-network-llms.txt
- group: other
  href: https://artifacts.apis.io/aztec-network/hosts/aztec-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aztec-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/aztec-network/vendors/aztec-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aztec-network-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aztec.network/media
- group: auth
  href: https://artifacts.apis.io/aztec-network/security/aztec-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aztec-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aztec.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aztec.network/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aztec.network/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aztec.network/developers/docs/aztec-js
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/aztec
- group: company
  title: ''
  type: Blog
  url: https://aztec.network/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AztecProtocol
- group: operate
  title: ''
  type: Roadmap
  url: https://aztec.network/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aztec.network/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aztec.network/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/aztec-network/terms/aztec-network-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aztec-network-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aztec-network/privacy/aztec-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aztec-network-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aztec-network/eligibility/aztec-network-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aztec-network-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aztec.network/.well-known/agent-skills/index.json
coverage:
  checked: '2026-09-27'
  detail: Developer documentation on docs.aztec.network provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 404
    url: https://docs.aztec.network/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Aztec Network is a decentralized, privacy‑preserving layer‑2 scaling solution on Ethereum. It enables developers to build applications with end‑to‑end privacy using its Noir programming language and zero‑knowledge proofs. The network focuses on composable privacy, programmable proof systems, and open‑source tooling, aiming to bring confidential smart contracts and private transactions to mainstream blockchain use cases.
image: https://cdn.prod.website-files.com/6847005bc403085c1aa846e0/689cacb514469cdab7b6c2cf_Aztec-cover.png
json_schemas:
- name: GetStatusResponse
  property_count: 2
  slug: aztec-network-get-status-response
- name: PostRequest
  property_count: 4
  slug: aztec-network-post-request
jsonld:
- class_count: 2
  name: Aztec Network Context
  property_count: 6
  slug: aztec-network-context
layout: provider
modified: '2026-09-27'
name: Aztec Network
nav: Providers
network: true
overview: 'Aztec Network is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Aztec Network API and Status API. Tagged areas include Company, Blockchain, Privacy, Layer 2, and Ethereum.


  The Aztec Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aztec Network''s developer surface includes getting-started guide, changelog, documentation, API reference, support, engineering blog, and 20 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Aztec Network API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: aztec-network-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 20.9
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 33.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aztec-network/aztec-network-2026-10-11T101327.png
security:
- kind: domain-security
  name: Aztec Network Domain Security
  slug: aztec-network-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aztec-network
tags:
- Company
- Blockchain
- Privacy
- Layer 2
- Ethereum
website: https://aztec.network/
---
