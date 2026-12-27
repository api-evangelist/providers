---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 17.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: FeatureJet API reference
  name: FeatureJet API
  slug: featurejet-api
- baseURL: https://api.featurejet.com
  baseurl_source: declared
  description: 'FeatureJet API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FeatureJet API
  slug: featurejet-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/featurejet-com/capabilities/featurejet-com-capability-edges.yml
  title: FeatureJet Business Capability Map
  type: CapabilityMap
  url: capabilities/featurejet-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/featurejet-com/plans/featurejet-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/featurejet-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/featurejet-com/rules/featurejet-com-rules.yml
  title: ''
  type: Spectral
  url: rules/featurejet-com-rules.yml
- group: design
  href: https://artifacts.apis.io/featurejet-com/json-ld/featurejet-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/featurejet-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/featurejet-com/vocabulary/featurejet-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/featurejet-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/featurejet-com/data-model/featurejet-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/featurejet-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/featurejet-com/changelog/featurejet-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/featurejet-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/featurejet-com/authentication/featurejet-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/featurejet-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/featurejet-com/conformance/featurejet-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/featurejet-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/featurejet-com/llms/featurejet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/featurejet-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/featurejet-com/mcp/featurejet-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/featurejet-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/featurejet-com/hosts/featurejet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/featurejet-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/featurejet-com/packages/featurejet-com-packages.yml
  title: ''
  type: Packages
  url: packages/featurejet-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://featurejet.com/legal/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@featurejet/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://featurejet.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://featurejet.com/pricing
- group: start
  title: ''
  type: Login
  url: https://featurejet.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://featurejet.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://featurejet.com/docs
- group: auth
  href: https://artifacts.apis.io/featurejet-com/security/featurejet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/featurejet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://featurejet.com/
coverage:
  detail: OpenAPI spec at https://api.featurejet.com/openapi.json belongs to another product (SignalWish) and does not describe FeatureJet's API.
  evidence:
  - status: 200
    url: https://api.featurejet.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: 'featurejet-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://featurejet.com/opengraph-image?af58680c83ecdff6
json_schemas:
- name: PatchApiV1BoardsRequest
  property_count: 5
  slug: featurejet-com-patch-api-v1-boards-request
- name: PatchApiV1BoardsResponse
  property_count: 1
  slug: featurejet-com-patch-api-v1-boards-response
- name: PatchApiV1BoardsSlugPostsIdRequest
  property_count: 8
  slug: featurejet-com-patch-api-v1-boards-slug-posts-id-request
- name: PostApiV1BoardsAcmeQueueResponse
  property_count: 4
  slug: featurejet-com-post-api-v1-boards-acme-queue-response
- name: PostApiV1BoardsSlugPostsIdEvidenceRequest
  property_count: 3
  slug: featurejet-com-post-api-v1-boards-slug-posts-id-evidence-request
- name: PostApiV1BoardsSlugPostsRequest
  property_count: 5
  slug: featurejet-com-post-api-v1-boards-slug-posts-request
jsonld:
- class_count: 36
  name: Featurejet Com Context
  property_count: 35
  slug: featurejet-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.featurejet.com requiring an API key.
  name: FeatureJet MCP Server
  slug: featurejet-com-mcp-yml
modified: '2026-11-07'
name: FeatureJet
nav: Providers
network: true
overview: 'FeatureJet is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Feedback board, AI Agents, Roadmaps, and Software-as-a-Service.


  The FeatureJet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FeatureJet''s developer surface includes changelog, authentication, pricing, getting-started guide, and 18 more developer resources.'
plans:
- name: FeatureJet Plans Pricing
  plan_count: 2
  slug: featurejet-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: FeatureJet API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: featurejet-com-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 35.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.58
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 30.2
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 35.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FeatureJet Authentication
  slug: featurejet-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FeatureJet Domain Security
  slug: featurejet-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: featurejet-com
tags:
- Feedback board
- AI Agents
- Roadmaps
- Software-as-a-Service
website: https://featurejet.com/
---
