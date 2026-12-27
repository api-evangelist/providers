---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SQD Agentic Access
  operation_count: 8
  slug: sqd-dev-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://portal.sqd.dev
  baseurl_source: declared
  description: Discover networks and inspect what a dataset currently holds.
  name: SQD Datasets API
  slug: sqd-dev-datasets-api
- baseURL: https://portal.sqd.dev
  baseurl_source: declared
  description: Read matching blocks as JSON Lines.
  name: SQD Streaming API
  slug: sqd-dev-streaming-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/sqd-dev/capabilities/sqd-dev-capability-edges.yml
  title: SQD Business Capability Map
  type: CapabilityMap
  url: capabilities/sqd-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sqd-dev/agentic-access/sqd-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sqd-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sqd-dev/plans/sqd-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sqd-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sqd-dev/rules/sqd-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sqd-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/sqd-dev/json-ld/sqd-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sqd-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/sqd-dev/vocabulary/sqd-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sqd-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sqd-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sqd-dev/data-model/sqd-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sqd-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/sqd-dev/cli/sqd-dev-cli.yml
  title: ''
  type: CLI
  url: cli/sqd-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/sqd-dev/authentication/sqd-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sqd-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/sqd-dev/errors/sqd-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sqd-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sqd-dev/conformance/sqd-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sqd-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sqd-dev/llms/sqd-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sqd-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/sqd-dev/a2a/sqd-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sqd-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sqd-dev/well-known/sqd-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sqd-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sqd-dev/hosts/sqd-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sqd-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sqd-dev/vendors/sqd-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sqd-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/sqd-dev/packages/sqd-dev-packages.yml
  title: ''
  type: Packages
  url: packages/sqd-dev-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://sqd.dev/sdk/
- group: commercial
  title: ''
  type: Pricing
  url: https://sqd.dev/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/subsquid
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.sqd.dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sqd.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://sqd.dev/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sqd.dev/en/portal/evm/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sqd.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sqd.dev/en/api/evm/introduction
- group: auth
  href: https://artifacts.apis.io/sqd-dev/security/sqd-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sqd-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sqd.dev/
created: '2026-11-25'
description: SQD (formerly Subsquid) provides an on‑chain data layer offering real‑time, historical and validated blockchain data across more than 110 networks. Developers can access free APIs for quick queries or enterprise portals for high‑volume, low‑latency needs, with support for custom indexing, GraphQL, and SDKs. The platform emphasizes security, scalability, and open‑source tooling, serving DeFi, NFT, and analytics use‑cases.
image: https://sqd.dev/og/default.png
json_schemas:
- name: Block
  property_count: 6
  slug: sqd-dev-block
- name: DataQuery
  property_count: 10
  slug: sqd-dev-data-query
- name: DatasetMetadata
  property_count: 4
  slug: sqd-dev-dataset-metadata
- name: Dataset
  property_count: 3
  slug: sqd-dev-dataset
- name: DatasetState
  property_count: 3
  slug: sqd-dev-dataset-state
- name: TimestampBlock
  property_count: 1
  slug: sqd-dev-timestamp-block
jsonld:
- class_count: 9
  name: Sqd Dev Context
  property_count: 24
  slug: sqd-dev-context
layout: provider
modified: '2026-11-25'
name: SQD
nav: Providers
network: true
overview: 'SQD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Datasets API and Streaming API. Tagged areas include Blockchain, Data, Onchain, and Developers.


  The SQD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SQD''s developer surface includes CLI, authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: SQD Plans Pricing
  plan_count: 5
  slug: sqd-dev-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: SQD API Rules
  rule_count: 75
  severity_counts:
    error: 68
    hint: 0
    info: 4
    warn: 3
  slug: sqd-dev-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.1
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SQD Authentication
  slug: sqd-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SQD Domain Security
  slug: sqd-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: sqd-dev-streaming
  slug: sqd-dev-streaming
  url: https://artifacts.apis.io/sqd-dev/skills/sqd-dev-streaming.md
slug: sqd-dev
tags:
- Blockchain
- Data
- Onchain
- Developers
website: https://sqd.dev/
---
