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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.helipod.io
  baseurl_source: declared
  description: 'Helipod Container API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Helipod Container API
  slug: container-api
- baseURL: https://api.helipod.io
  baseurl_source: declared
  description: 'Helipod core API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Helipod core API
  slug: core-api
- baseURL: https://api.helipod.io
  baseurl_source: declared
  description: 'Helipod Email API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Helipod Email API
  slug: email-api
- baseURL: https://api.helipod.io
  baseurl_source: declared
  description: 'Helipod VPS API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Helipod VPS API
  slug: vps-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/helipod-io/capabilities/helipod-io-capability-edges.yml
  title: Helipod Business Capability Map
  type: CapabilityMap
  url: capabilities/helipod-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/helipod-io/plans/helipod-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helipod-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/helipod-io/rules/helipod-io-rules.yml
  title: ''
  type: Spectral
  url: rules/helipod-io-rules.yml
- group: design
  href: https://artifacts.apis.io/helipod-io/json-ld/helipod-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helipod-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/helipod-io/vocabulary/helipod-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helipod-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/helipod-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/helipod-io/data-model/helipod-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helipod-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/helipod-io/cli/helipod-io-cli.yml
  title: ''
  type: CLI
  url: cli/helipod-io-cli.yml
- group: design
  href: https://artifacts.apis.io/helipod-io/conventions/helipod-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/helipod-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/helipod-io/conventions/helipod-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/helipod-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/helipod-io/authentication/helipod-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helipod-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/helipod-io/conformance/helipod-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helipod-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/helipod-io/llms/helipod-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helipod-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/helipod-io/mcp/helipod-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/helipod-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/helipod-io/well-known/helipod-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helipod-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/helipod-io/hosts/helipod-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helipod-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/helipod-io/vendors/helipod-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helipod-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/helipod-io/packages/helipod-io-packages.yml
  title: ''
  type: SDKs
  url: packages/helipod-io-packages.yml
- group: build
  href: https://artifacts.apis.io/helipod-io/packages/helipod-io-packages.yml
  title: ''
  type: Packages
  url: packages/helipod-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helipod.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helipod.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://helipod.io/pricing
- group: start
  title: ''
  type: Login
  url: https://helipod.io/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://helipod.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://helipod.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.helipod.io/
- group: auth
  href: https://artifacts.apis.io/helipod-io/security/helipod-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helipod-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helipod.io/
coverage:
  checked: '2026-11-11'
  detail: Provider documentation pages are publicly accessible but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 403
    url: https://docs.helipod.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Helipod is an Indonesian Platform as a Service (PaaS) enabling developers to deploy web applications, APIs, and AI workloads within minutes. It offers QRIS and local bank payments, no international credit cards, and servers located in Jakarta, serving Indonesia and Southeast Asia.
image: https://helipod.io/og-image.webp
json_schemas:
- name: GetApiContainersEnvironmentsResponse
  property_count: 3
  slug: helipod-io-get-api-containers-environments-response
- name: GetApiVpsPlansResponse
  property_count: 2
  slug: helipod-io-get-api-vps-plans-response
- name: PatchApiContainersServicesRequest
  property_count: 3
  slug: helipod-io-patch-api-containers-services-request
- name: PostApiContainersEnvironmentsRequest
  property_count: 7
  slug: helipod-io-post-api-containers-environments-request
- name: PostApiContainersServicesResponse
  property_count: 2
  slug: helipod-io-post-api-containers-services-response
- name: PostApiDatabasesResponse
  property_count: 2
  slug: helipod-io-post-api-databases-response
- name: PostApiDomainsMineRequest
  property_count: 2
  slug: helipod-io-post-api-domains-mine-request
- name: PostApiDomainsMineResponse
  property_count: 2
  slug: helipod-io-post-api-domains-mine-response
- name: PostApiEmailJobsEml8F21C0A94D7B4C2E9A1FResponse
  property_count: 2
  slug: helipod-io-post-api-email-jobs-eml8-f21-c0-a94-d7-b4-c2-e9-a1-fresponse
- name: PostApiEmailKeysRequest
  property_count: 1
  slug: helipod-io-post-api-email-keys-request
- name: PostApiEmailSendBatchRequest
  property_count: 1
  slug: helipod-io-post-api-email-send-batch-request
- name: PostApiEmailSendBatchResponse
  property_count: 4
  slug: helipod-io-post-api-email-send-batch-response
- name: PostApiEmailSendRequest
  property_count: 9
  slug: helipod-io-post-api-email-send-request
- name: PostApiEmailSendResponse
  property_count: 2
  slug: helipod-io-post-api-email-send-response
- name: PostApiEmailTemplatesRequest
  property_count: 4
  slug: helipod-io-post-api-email-templates-request
- name: PostApiVpsRequest
  property_count: 7
  slug: helipod-io-post-api-vps-request
- name: PostApiVpsResponse
  property_count: 2
  slug: helipod-io-post-api-vps-response
- name: PostApiVps1F757Fd598D1490A81A058B5798A5815FirewallRequest
  property_count: 1
  slug: helipod-io-post-api-vps1-f757-fd598-d1490-a81-a058-b5798-a5815-firewall-request
- name: PostApiVps1F757Fd598D1490A81A058B5798A5815PortsRequest
  property_count: 4
  slug: helipod-io-post-api-vps1-f757-fd598-d1490-a81-a058-b5798-a5815-ports-request
- name: PostApiVps1F757Fd598D1490A81A058B5798A5815RenewRequest
  property_count: 1
  slug: helipod-io-post-api-vps1-f757-fd598-d1490-a81-a058-b5798-a5815-renew-request
- name: PostApiVps1F757Fd598D1490A81A058B5798A5815SnapshotsResponse
  property_count: 2
  slug: helipod-io-post-api-vps1-f757-fd598-d1490-a81-a058-b5798-a5815-snapshots-response
- name: PostRequest
  property_count: 3
  slug: helipod-io-post-request
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: helipod-io-post-v1-chat-completions-request
- name: PutApiContainersServicesResponse
  property_count: 3
  slug: helipod-io-put-api-containers-services-response
jsonld:
- class_count: 37
  name: Helipod Io Context
  property_count: 52
  slug: helipod-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.helipod.io.
  name: Helipod MCP Server
  slug: helipod-io-mcp-yml
modified: '2026-11-11'
name: Helipod
nav: Providers
network: true
overview: 'Helipod is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Container API, core API, Email API, and 1 more. Tagged areas include Cloud, Platform-as-a-Service, Indonesia, Hosting, and Developers.


  The Helipod catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Helipod''s developer surface includes CLI, authentication, pricing, changelog, engineering blog, documentation, and 22 more developer resources.'
plans:
- name: Helipod Plans Pricing
  plan_count: 9
  slug: helipod-io-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Helipod API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: helipod-io-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 40.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.86
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.3
    discoverability: 80.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/helipod-io/helipod-io-2026-12-08T214228.png
security:
- kind: authentication
  name: Helipod Authentication
  slug: helipod-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Helipod Domain Security
  slug: helipod-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: helipod-io-create-vps-with-firewall
  slug: helipod-io-create-vps-with-firewall
  url: https://artifacts.apis.io/helipod-io/skills/helipod-io-create-vps-with-firewall.md
slug: helipod-io
tags:
- Cloud
- Platform-as-a-Service
- Indonesia
- Hosting
- Developers
website: https://helipod.io/
---
