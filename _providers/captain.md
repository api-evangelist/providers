---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Captain provides a File Search API for unstructured data, with endpoints for collections, indexing, querying, sync, and document inspection.
  name: Captain API
  slug: captain-api-2
- baseURL: https://api.captain.dev
  baseurl_source: declared
  description: Captain API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Captain API
  slug: captain-api
artifact_total: 16
asyncapis:
- description: ''
  name: Captain Webhooks
  slug: captain-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/captain/plans/captain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/captain-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/captain/rules/captain-rules.yml
  title: ''
  type: Spectral
  url: rules/captain-rules.yml
- group: design
  href: https://artifacts.apis.io/captain/json-ld/captain-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/captain-context.jsonld
- group: design
  href: https://artifacts.apis.io/captain/vocabulary/captain-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/captain-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/captain/asyncapi/captain-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/captain-webhooks.yml
- group: design
  href: https://artifacts.apis.io/captain/data-model/captain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/captain-data-model.yml
- group: operate
  href: https://artifacts.apis.io/captain/changelog/captain-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/captain-changelog.yml
- group: design
  href: https://artifacts.apis.io/captain/conventions/captain-conventions.yml
  title: ''
  type: Conventions
  url: conventions/captain-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.captain.dev/
- group: auth
  href: https://artifacts.apis.io/captain/security/captain-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/captain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/captain/authentication/captain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/captain-authentication.yml
- group: design
  href: https://artifacts.apis.io/captain/conformance/captain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/captain-conformance.yml
- group: agent
  href: https://artifacts.apis.io/captain/llms/captain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/captain-llms.txt
- group: agent
  href: https://artifacts.apis.io/captain/mcp/captain-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/captain-mcp.yml
- group: agent
  href: https://artifacts.apis.io/captain/well-known/captain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/captain-well-known.yml
- group: other
  href: https://artifacts.apis.io/captain/hosts/captain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/captain-hosts.yml
- group: other
  href: https://artifacts.apis.io/captain/vendors/captain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/captain-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.captain.dev/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.captain.dev/
- group: start
  title: ''
  type: SignUp
  url: https://www.captain.dev/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.captain.dev/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.captain.dev/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runcaptain
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.captain.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.captain.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.captain.dev/reference/v3/query
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.captain.dev/guides/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.captain.dev/
- group: auth
  href: https://artifacts.apis.io/captain/security/captain-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/captain-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/captain/security/captain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/captain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/captain/security/captain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://captain.dev
coverage:
  checked: '2026-12-13'
  detail: Docs are served as a JavaScript single‑page app with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.captain.dev
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Captain provides high‑accuracy, AI‑powered file search infrastructure. It indexes a company’s own files from sources such as S3, SharePoint, Google Drive, and other cloud storage, keeping the index in sync as files change. Users can query the indexed content via a search API built for multimodal content at petabyte scale, with free queries and a pricing model that starts at $0 per month.
image: https://www.captain.dev/opengraph-image.jpg
json_schemas:
- name: GetV2JobsJobidResponse
  property_count: 25
  slug: captain-get-v2-jobs-jobid-response
- name: PostV2CollectionsCollectionnameQueryRequest
  property_count: 7
  slug: captain-post-v2-collections-collectionname-query-request
- name: PostV2CollectionsCollectionnameQueryResponse
  property_count: 11
  slug: captain-post-v2-collections-collectionname-query-response
- name: PostV3CollectionsCollectionnameQueryRequest
  property_count: 11
  slug: captain-post-v3-collections-collectionname-query-request
- name: PostV3CollectionsCollectionnameQueryResponse
  property_count: 13
  slug: captain-post-v3-collections-collectionname-query-response
jsonld:
- class_count: 5
  name: Captain Context
  property_count: 51
  slug: captain-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.captain.dev.
  name: Captain MCP Server
  slug: captain-mcp-yml
modified: '2026-12-13'
name: Captain
nav: Providers
network: true
overview: 'Captain is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, File-Search, Cloud Storage, and Multi-Modal.


  The Captain catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Captain''s developer surface includes changelog, authentication, signup flow, pricing, engineering blog, API reference, getting-started guide, and 25 more developer resources.'
plans:
- name: Captain Plans Pricing
  plan_count: 1
  slug: captain-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Captain API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: captain-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.36
      facet: regulatory
      mean: 17.9
      score: 33.6
      weight: 0.15
    base: 46.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.3
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 41.9
    discoverability: 76.7
    operational_transparency: 50.0
  previous_composite: 49.3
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Captain Authentication
  slug: captain-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Captain Domain Security
  slug: captain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Captain Vulnerability Disclosure
  slug: captain-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Captain Trust Center
  slug: captain-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: captain
tags:
- Company
- Artificial Intelligence
- File-Search
- Cloud Storage
- Multi-Modal
website: https://captain.dev
---
