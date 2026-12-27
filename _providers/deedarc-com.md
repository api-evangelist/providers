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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 39.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.deedarc.com/v1
  baseurl_source: declared
  description: UK company bridging quotes, account access and support. Examples are synthetic. Use the current DeedArc result. Lenders make lending decisions.
  name: DeedArc V1 API
  slug: deedarc-v1-api
artifact_total: 8
asyncapis:
- description: ''
  name: Deedarc Com Webhooks
  slug: deedarc-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/deedarc-com/rules/deedarc-com-rules.yml
  title: ''
  type: Spectral
  url: rules/deedarc-com-rules.yml
- group: design
  href: https://artifacts.apis.io/deedarc-com/json-ld/deedarc-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deedarc-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/deedarc-com/vocabulary/deedarc-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deedarc-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deedarc-com/asyncapi/deedarc-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/deedarc-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/deedarc-com/data-model/deedarc-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deedarc-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://deedarc.com/security/
- group: auth
  href: https://artifacts.apis.io/deedarc-com/authentication/deedarc-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deedarc-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/deedarc-com/errors/deedarc-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deedarc-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deedarc-com/conformance/deedarc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deedarc-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deedarc-com/llms/deedarc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deedarc-com-llms.txt
- group: build
  href: https://artifacts.apis.io/deedarc-com/mcp/deedarc-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/deedarc-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/deedarc-com/mcp/deedarc-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deedarc-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deedarc-com/well-known/deedarc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deedarc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/deedarc-com/hosts/deedarc-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/deedarc-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://deedarc.com/webhooks/
- group: operate
  title: ''
  type: Support
  url: https://deedarc.com/help/
- group: start
  title: ''
  type: SignUp
  url: https://deedarc.com/create-account/
- group: auth
  title: ''
  type: Security
  url: https://deedarc.com/security/
- group: company
  title: ''
  type: Blog
  url: https://deedarc.com/blog
- group: auth
  href: https://artifacts.apis.io/deedarc-com/security/deedarc-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deedarc-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/deedarc-com/security/deedarc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deedarc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deedarc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://deedarc.com/rest-api/
- group: docs
  title: ''
  type: APIReference
  url: https://deedarc.com/rest-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://deedarc.com/docs/rest-quickstart/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deedarc.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deedarc.com/terms/
created: '2026-12-25'
description: DeedArc provides a public REST API for UK bridging finance, offering estimates and scenario calculations for bridging loans. The service enables borrowers, lenders, and intermediaries to compare loan offers, calculate costs, and automate loan workflows through programmatic access. It includes endpoints for loan capabilities, calculations, and webhook notifications, supporting integration into fintech platforms and brokerage tools.
image: https://deedarc.com/brand/social/deedarc-borrower.jpg?v=23649c89b3ee
jsonld:
- class_count: 1
  name: Deedarc Com Context
  property_count: 8
  slug: deedarc-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.deedarc.com.
  name: DeedArc MCP Server
  slug: deedarc-com-mcp-yml
modified: '2026-12-25'
name: DeedArc
nav: Providers
network: true
overview: 'DeedArc publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: V1 API. Tagged areas include Finance, Bridging Loans, United Kingdom, and Fintech.


  The DeedArc catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DeedArc''s developer surface includes authentication, support, signup flow, engineering blog, documentation, API reference, getting-started guide, and 20 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: DeedArc API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: deedarc-com-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.6
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 45.5
    developer_ergonomics: 46.5
    discoverability: 66.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DeedArc Authentication
  slug: deedarc-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DeedArc Domain Security
  slug: deedarc-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: DeedArc Trust Center
  slug: deedarc-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: deedarc-com
tags:
- Finance
- Bridging Loans
- United Kingdom
- Fintech
website: https://deedarc.com/
---
