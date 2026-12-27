---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://ihateemail.io
  baseurl_source: declared
  description: JSON over HTTPS for domain and IP deliverability checks, bulk checks, DNS record generation with optional DKIM key pairs, one-time test inboxes and raw message analysis. Contract generated from the do
  name: ihateemail.io API
  slug: ihateemail-io-api
- description: Anonymous remote MCP server (Streamable HTTP) exposing check_domain and generate_records, the same checks as the anonymous API, for Claude, Cursor, VS Code and other MCP clients.
  name: ihateemail.io MCP Server
  slug: ihateemail-io-mcp-server
artifact_total: 17
asyncapis:
- description: ''
  name: Ihateemail Io Webhooks
  slug: ihateemail-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/ihateemail-io/rate-limits/ihateemail-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ihateemail-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ihateemail-io/plans/ihateemail-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ihateemail-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ihateemail-io/rules/ihateemail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ihateemail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ihateemail-io/json-ld/ihateemail-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ihateemail-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ihateemail-io/vocabulary/ihateemail-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ihateemail-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ihateemail-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ihateemail-io/asyncapi/ihateemail-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ihateemail-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ihateemail-io/data-model/ihateemail-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ihateemail-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ihateemail-io/conventions/ihateemail-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ihateemail-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ihateemail-io/authentication/ihateemail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ihateemail-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ihateemail-io/errors/ihateemail-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ihateemail-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ihateemail-io/conformance/ihateemail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ihateemail-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ihateemail-io/llms/ihateemail-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ihateemail-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ihateemail-io/mcp/ihateemail-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ihateemail-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ihateemail-io/mcp/ihateemail-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ihateemail-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ihateemail-io/well-known/ihateemail-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ihateemail-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ihateemail-io/hosts/ihateemail-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ihateemail-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ihateemail-io/integrations/ihateemail-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ihateemail-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ihateemail-io/vendors/ihateemail-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ihateemail-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://ihateemail.io/guides/dmarc-record-setup
- group: auth
  href: https://artifacts.apis.io/ihateemail-io/security/ihateemail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ihateemail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ihateemail.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ihateemail.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://ihateemail.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://ihateemail.io/blog
- group: start
  title: ''
  type: Login
  url: https://ihateemail.io/signin
- group: start
  title: ''
  type: SignUp
  url: https://ihateemail.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ihateemail.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ihateemail.io/privacy
created: '2026-12-25'
description: ihateemail.io is a free email deliverability checker built and run by Avagama Consulting. It checks a domain's SPF, DKIM, DMARC, MX, TLS, blacklists, DNSSEC, MTA-STS, TLS-RPT and BIMI, generates the DNS records a domain should publish, offers one-time test inboxes and raw message analysis, and exposes the same checks as a JSON API and an anonymous remote MCP server, alongside guides and research on how companies authenticate their email.
image: https://ihateemail.io/static/og-card.png
json_schemas:
- name: GetApiCheckResponse
  property_count: 4
  slug: ihateemail-io-get-api-check-response
- name: GetApiGenerateResponse
  property_count: 4
  slug: ihateemail-io-get-api-generate-response
- name: GetApiTestIdResponse
  property_count: 2
  slug: ihateemail-io-get-api-test-id-response
- name: PostApiBulkRequest
  property_count: 3
  slug: ihateemail-io-post-api-bulk-request
- name: PostApiTestResponse
  property_count: 2
  slug: ihateemail-io-post-api-test-response
jsonld:
- class_count: 5
  name: Ihateemail Io Context
  property_count: 11
  slug: ihateemail-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at ihateemail.io over streamable HTTP; 2 tools listed.
  name: ihateemail.io MCP Server
  slug: ihateemail-io
modified: '2026-12-25'
name: ihateemail.io
nav: Providers
network: true
overview: 'ihateemail.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Email Deliverability, DMARC, and SPF.


  The ihateemail.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ihateemail.io''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, signup flow, and 23 more developer resources.'
plans:
- name: ihateemail.io Plans Pricing
  plan_count: 2
  slug: ihateemail-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: ihateemail.io Rate Limits
  slug: ihateemail-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: ihateemail.io API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: ihateemail-io-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 40.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.16
  coverage:
    artifact_dirs: 24
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ihateemail.io Authentication
  slug: ihateemail-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ihateemail.io Domain Security
  slug: ihateemail-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: check-and-fix-domain
  slug: ihateemail-io-check-and-fix-domain
  url: https://artifacts.apis.io/ihateemail-io/skills/ihateemail-io-check-and-fix-domain.md
- name: test-an-email
  slug: ihateemail-io-test-an-email
  url: https://artifacts.apis.io/ihateemail-io/skills/ihateemail-io-test-an-email.md
slug: ihateemail-io
tags:
- Company
- Email
- Email Deliverability
- DMARC
- SPF
- DKIM
- DNS
- MCP
website: https://ihateemail.io/
---
