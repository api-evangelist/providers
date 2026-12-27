---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Hosted Model Context Protocol server over Streamable HTTP that gives AI agents read-only tools to look up and verify Certified Execution Records, Project Bundles, governed execution records and Node r
  name: NexArt MCP Server
  slug: nexart-mcp-server
- baseURL: https://node.nexart.io
  baseurl_source: declared
  description: HTTP API of the NexArt Attestation Node, which validates sealed CER bundles, issues Ed25519-signed attestation receipts and verification envelopes, registers Project Bundles, performs stateless verifi
  name: NexArt Attestation Node API
  slug: nexart-attestation-node-api
- baseURL: https://bridge.nexart.io
  baseurl_source: declared
  description: Tenant-scoped API for authoring and publishing evidence mapping profiles, ingesting operational or custom JSON events through a published profile to produce Certified Execution Records, retrieving res
  name: NexArt Evidence Bridge API
  slug: nexart-evidence-bridge-api
artifact_total: 21
common:
- group: operate
  href: https://artifacts.apis.io/nexart-io/rate-limits/nexart-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexart-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nexart-io/plans/nexart-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexart-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexart-io/rules/nexart-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nexart-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nexart-io/json-ld/nexart-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexart-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexart-io/vocabulary/nexart-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexart-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nexart-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexart-io/data-model/nexart-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexart-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/nexart-io/cli/nexart-io-cli.yml
  title: ''
  type: CLI
  url: cli/nexart-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/nexart-io/changelog/nexart-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexart-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nexart-io/conventions/nexart-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nexart-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexart-io/conventions/nexart-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexart-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nexart-io/authentication/nexart-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexart-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/nexart-io/lifecycle/nexart-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nexart-io-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nexart.io/
- group: design
  href: https://artifacts.apis.io/nexart-io/lifecycle/nexart-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexart-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nexart-io/errors/nexart-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexart-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nexart-io/conformance/nexart-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexart-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexart-io/llms/nexart-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexart-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nexart-io/mcp/nexart-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nexart-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nexart-io/mcp/nexart-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexart-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nexart-io/hosts/nexart-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nexart-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nexart-io/integrations/nexart-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nexart-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nexart-io/vendors/nexart-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nexart-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nexart-io/packages/nexart-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nexart-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nexart-io/packages/nexart-io-packages.yml
  title: ''
  type: Packages
  url: packages/nexart-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://nexart.io/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nexart.io/docs/release-notes
- group: auth
  href: https://artifacts.apis.io/nexart-io/security/nexart-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexart-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexart-io/security/nexart-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexart-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexart.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexart.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexart.io/docs/evidence-bridge/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexart.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://nexart.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/artnames
- group: commercial
  title: ''
  type: Pricing
  url: https://nexart.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexart.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexart.io/terms
- group: operate
  title: ''
  type: Support
  url: https://nexart.io/contact
- group: other
  title: ''
  type: Leadership
  url: https://nexart.io/team
- group: start
  title: ''
  type: Portal
  url: https://verify.nexart.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nexart.io/privacy
created: '2026-12-25'
description: 'NexArt provides verifiable AI execution infrastructure: Certified Execution Records (CERs) are cryptographically sealed, hash-bound records of an AI or deterministic execution that anyone can verify independently without trusting NexArt. Developers create CERs locally with the @nexart SDKs and CLI, have them attested by the NexArt Attestation Node (Ed25519-signed receipts), map existing operational JSON or OpenTelemetry evidence through the Evidence Bridge, and give AI agents verification and recording tools through the hosted NexArt MCP Server at mcp.nexart.io. Records can be verified publicly at verify.nexart.io.'
image: https://nexart.io/og/og-home.png
json_schemas:
- name: PostApiRenderResponse
  property_count: 7
  slug: nexart-io-post-api-render-response
- name: PostApiV1IngestProfileidRevisionResponse
  property_count: 3
  slug: nexart-io-post-api-v1-ingest-profileid-revision-response
- name: PostV1CerAiCertifyRequest
  property_count: 5
  slug: nexart-io-post-v1-cer-ai-certify-request
- name: PostV1CerAiCreateRequest
  property_count: 5
  slug: nexart-io-post-v1-cer-ai-create-request
- name: PostV1CerAiCreateResponse
  property_count: 5
  slug: nexart-io-post-v1-cer-ai-create-response
- name: PostV1ProjectBundleRegisterRequest
  property_count: 5
  slug: nexart-io-post-v1-project-bundle-register-request
- name: PostVerifyRequest
  property_count: 4
  slug: nexart-io-post-verify-request
jsonld:
- class_count: 17
  name: Nexart Io Context
  property_count: 37
  slug: nexart-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nexart.io requiring an API key; 9 tools listed.
  name: NexArt MCP Server
  slug: nexart-mcp-server
modified: '2026-12-25'
name: NexArt
nav: Providers
network: true
overview: 'NexArt is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Attestation Node API, Evidence Bridge API, and 1 more. Tagged areas include Company, Artificial Intelligence, AI Governance, Verification, and Attestation.


  The NexArt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NexArt''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 35 more developer resources.'
plans:
- name: NexArt Plans Pricing
  plan_count: 5
  slug: nexart-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: NexArt Rate Limits
  slug: nexart-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: NexArt API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: nexart-io-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 15.1
      score: 30.3
      weight: 0.15
    base: 54.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.08
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 28.6
    developer_ergonomics: 73.8
    discoverability: 81.7
    operational_transparency: 69.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NexArt Authentication
  slug: nexart-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: NexArt Domain Security
  slug: nexart-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: NexArt Trust Center
  slug: nexart-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: nexart-io-certify-ai-execution
  slug: nexart-io-certify-ai-execution
  url: https://artifacts.apis.io/nexart-io/skills/nexart-io-certify-ai-execution.md
- name: nexart-io-ingest-evidence-bridge-event
  slug: nexart-io-ingest-evidence-bridge-event
  url: https://artifacts.apis.io/nexart-io/skills/nexart-io-ingest-evidence-bridge-event.md
- name: nexart-io-register-project-bundle
  slug: nexart-io-register-project-bundle
  url: https://artifacts.apis.io/nexart-io/skills/nexart-io-register-project-bundle.md
slug: nexart-io
tags:
- Company
- Artificial Intelligence
- AI Governance
- Verification
- Attestation
- Audit Trail
- Cryptography
- MCP
- Compliance
- Agents
website: https://nexart.io/
---
