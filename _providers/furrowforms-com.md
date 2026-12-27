---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Furrow Forms provides a form backend with public submit endpoint and MCP integration. Documentation at https://furrowforms.com/docs.
  name: Furrow Forms API
  slug: furrow-forms-api
- baseURL: https://api.furrowforms.com
  baseurl_source: declared
  description: 'Furrow Forms API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Furrow Forms API
  slug: furrowforms-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/furrowforms-com/capabilities/furrowforms-com-capability-edges.yml
  title: Furrow Forms Business Capability Map
  type: CapabilityMap
  url: capabilities/furrowforms-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/furrowforms-com/plans/furrowforms-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/furrowforms-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/furrowforms-com/rules/furrowforms-com-rules.yml
  title: ''
  type: Spectral
  url: rules/furrowforms-com-rules.yml
- group: design
  href: https://artifacts.apis.io/furrowforms-com/json-ld/furrowforms-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/furrowforms-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/furrowforms-com/vocabulary/furrowforms-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/furrowforms-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/furrowforms-com/data-model/furrowforms-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/furrowforms-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/furrowforms-com/cli/furrowforms-com-cli.yml
  title: ''
  type: CLI
  url: cli/furrowforms-com-cli.yml
- group: design
  href: https://artifacts.apis.io/furrowforms-com/conventions/furrowforms-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/furrowforms-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/furrowforms-com/conventions/furrowforms-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/furrowforms-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/furrowforms-com/authentication/furrowforms-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/furrowforms-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/furrowforms-com/conformance/furrowforms-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/furrowforms-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/furrowforms-com/llms/furrowforms-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/furrowforms-com-llms.txt
- group: build
  href: https://artifacts.apis.io/furrowforms-com/mcp/furrowforms-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/furrowforms-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/furrowforms-com/mcp/furrowforms-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/furrowforms-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/furrowforms-com/well-known/furrowforms-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/furrowforms-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/furrowforms-com/hosts/furrowforms-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/furrowforms-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/furrowforms-com/vendors/furrowforms-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/furrowforms-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://api.furrowforms.com/api/register
- group: start
  title: ''
  type: GettingStarted
  url: https://furrowforms.com/ai
- group: auth
  href: https://artifacts.apis.io/furrowforms-com/security/furrowforms-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/furrowforms-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://furrowforms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://furrowforms.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://furrowforms.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://furrowforms.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://furrowforms.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://furrowforms.com/privacy
created: '2026-11-09'
description: Furrow Forms provides a form backend for vibe‑coded websites, enabling AI agents to register, provision, and wire form snippets, filter spam, verify webhooks, and operate over MCP and REST. It supports free and pro tiers, integrates with Cursor, Claude Code, Lovable, Bolt, and v0, and offers HMAC‑signed webhooks with retries, settings inheritance, and layered spam protection.
image: https://furrowforms.com/og/home.png
json_schemas:
- name: PostApiRegisterRequest
  property_count: 3
  slug: furrowforms-com-post-api-register-request
- name: PostApiRegisterVerifyRequest
  property_count: 2
  slug: furrowforms-com-post-api-register-verify-request
- name: PostApiRegisterVerifyResponse
  property_count: 1
  slug: furrowforms-com-post-api-register-verify-response
jsonld:
- class_count: 3
  name: Furrowforms Com Context
  property_count: 5
  slug: furrowforms-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.furrowforms.com.
  name: Furrow Forms MCP Server
  slug: furrowforms-com-mcp-yml
modified: '2026-11-09'
name: Furrow Forms
nav: Providers
network: true
overview: 'Furrow Forms is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Forms, Backend, Artificial Intelligence, and Integration.


  The Furrow Forms catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Furrow Forms'' developer surface includes CLI, authentication, signup flow, getting-started guide, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: Furrow Forms Plans Pricing
  plan_count: 3
  slug: furrowforms-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Furrow Forms API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: furrowforms-com-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 37.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.25
  coverage:
    artifact_dirs: 23
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/furrowforms-com/furrowforms-com-2026-12-08T211120.png
security:
- kind: authentication
  name: Furrow Forms Authentication
  slug: furrowforms-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Furrow Forms Domain Security
  slug: furrowforms-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: furrowforms-com
tags:
- Company
- Forms
- Backend
- Artificial Intelligence
- Integration
website: https://furrowforms.com/
---
