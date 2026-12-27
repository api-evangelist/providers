---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.clearout.io
  baseurl_source: declared
  description: 'Clearout API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Clearout API
  slug: clearout-api
artifact_total: 14
asyncapis:
- description: ''
  name: Clearout Webhooks
  slug: clearout-webhooks
common:
- group: design
  href: https://artifacts.apis.io/clearout/rules/clearout-rules.yml
  title: ''
  type: Spectral
  url: rules/clearout-rules.yml
- group: design
  href: https://artifacts.apis.io/clearout/json-ld/clearout-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearout-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearout/vocabulary/clearout-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clearout-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clearout/asyncapi/clearout-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clearout-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clearout/data-model/clearout-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearout-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.clearout.io/
- group: auth
  href: https://artifacts.apis.io/clearout/authentication/clearout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearout-authentication.yml
- group: design
  href: https://artifacts.apis.io/clearout/conformance/clearout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearout-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clearout/llms/clearout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearout-llms.txt
- group: agent
  href: https://artifacts.apis.io/clearout/mcp/clearout-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clearout-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clearout/well-known/clearout-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearout-well-known.yml
- group: other
  href: https://artifacts.apis.io/clearout/hosts/clearout-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clearout-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearout/vendors/clearout-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clearout-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearout.io/terms-condition
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clearout.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.clearout.io/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearout.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://clearout.io/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clearout.io/data-pulse/implementation-and-setup
- group: docs
  title: ''
  type: Documentation
  url: https://dev.clearout.io/
- group: auth
  href: https://artifacts.apis.io/clearout/security/clearout-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clearout-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clearout/security/clearout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearout-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clearout.io/
coverage:
  checked: '2026-11-16'
  detail: Documentation provides API details but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://docs.clearout.io/developers/api/overview.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Clearout provides email validation, email finder, and sales prospecting tools to help businesses verify and discover email addresses. Their platform offers bulk email verification, real‑time API access, and integrations such as a Chrome extension and Google Sheets add‑on, enabling users to enrich leads, reduce bounce rates, and improve outreach efficiency across marketing and sales workflows.
image: https://clearout.io/wp-content/uploads/2018/01/clearout_homepage_infographic.png
json_schemas:
- name: PostOauth2TokenRequest
  property_count: 8
  slug: clearout-post-oauth2-token-request
- name: PostOauth2TokenResponse
  property_count: 5
  slug: clearout-post-oauth2-token-response
- name: PostV2EmailFinderBulkResponse
  property_count: 5
  slug: clearout-post-v2-email-finder-bulk-response
- name: PostV2EmailFinderDownloadResultResponse
  property_count: 4
  slug: clearout-post-v2-email-finder-download-result-response
- name: PostV2EmailFinderInstantRequest
  property_count: 4
  slug: clearout-post-v2-email-finder-instant-request
- name: PostV2EmailFinderInstantResponse
  property_count: 7
  slug: clearout-post-v2-email-finder-instant-response
jsonld:
- class_count: 23
  name: Clearout Context
  property_count: 28
  slug: clearout-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.clearout.io requiring OAuth.
  name: Clearout MCP Server
  slug: clearout-mcp-yml
modified: '2026-11-15'
name: Clearout
nav: Providers
network: true
overview: 'Clearout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Verification, Email Finder, Sales Prospecting, and Data Enrichment.


  The Clearout catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Clearout''s developer surface includes authentication, signup flow, pricing, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Clearout API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: clearout-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 30.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.18
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.2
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
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clearout Authentication
  slug: clearout-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clearout Domain Security
  slug: clearout-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Clearout Trust Center
  slug: clearout-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: clearout
tags:
- Company
- Email Verification
- Email Finder
- Sales Prospecting
- Data Enrichment
website: https://clearout.io/
---
