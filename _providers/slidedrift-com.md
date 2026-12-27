---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SlideDrift Agentic Access
  operation_count: 6
  slug: slidedrift-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://slidedrift.com
  baseurl_source: declared
  description: Public machine-readable descriptions of the supported agent interface.
  name: SlideDrift Discovery API
  slug: slidedrift-com-discovery-api
- baseURL: https://slidedrift.com
  baseurl_source: declared
  description: OAuth-protected Streamable HTTP transport for SlideDrift MCP.
  name: SlideDrift MCP API
  slug: slidedrift-com-mcp-api
- baseURL: https://slidedrift.com
  baseurl_source: declared
  description: The Openapi.json API from SlideDrift — 1 operation(s) for openapi.json.
  name: SlideDrift Openapi.json API
  slug: slidedrift-com-openapi-json-api
- baseURL: https://slidedrift.com
  baseurl_source: declared
  description: The SlideDrift Agent API API from SlideDrift — 1 operation(s) for slidedrift agent api.
  name: SlideDrift SlideDrift Agent API
  slug: slidedrift-com-slidedrift-agent-api-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/slidedrift-com/capabilities/slidedrift-com-capability-edges.yml
  title: SlideDrift Business Capability Map
  type: CapabilityMap
  url: capabilities/slidedrift-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/slidedrift-com/agentic-access/slidedrift-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slidedrift-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/slidedrift-com/plans/slidedrift-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slidedrift-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slidedrift-com/rules/slidedrift-com-rules.yml
  title: ''
  type: Spectral
  url: rules/slidedrift-com-rules.yml
- group: design
  href: https://artifacts.apis.io/slidedrift-com/json-ld/slidedrift-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slidedrift-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/slidedrift-com/vocabulary/slidedrift-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slidedrift-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slidedrift-com/data-model/slidedrift-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slidedrift-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/slidedrift-com/changelog/slidedrift-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slidedrift-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/slidedrift-com/security/slidedrift-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/slidedrift-com-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://slidedrift.com/developers/deprecation
- group: design
  href: https://artifacts.apis.io/slidedrift-com/lifecycle/slidedrift-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slidedrift-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/slidedrift-com/errors/slidedrift-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slidedrift-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slidedrift-com/conformance/slidedrift-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slidedrift-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slidedrift-com/llms/slidedrift-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slidedrift-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/slidedrift-com/well-known/slidedrift-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slidedrift-com-security.txt
- group: agent
  href: https://artifacts.apis.io/slidedrift-com/well-known/slidedrift-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slidedrift-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slidedrift-com/hosts/slidedrift-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slidedrift-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/slidedrift-com/vendors/slidedrift-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slidedrift-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slidedrift.com/terms
- group: operate
  title: ''
  type: Support
  url: https://slidedrift.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slidedrift.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://slidedrift.com/pricing
- group: start
  title: ''
  type: Login
  url: https://slidedrift.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://slidedrift.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://slidedrift.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://slidedrift.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://slidedrift.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://slidedrift.com/developers
- group: auth
  href: https://artifacts.apis.io/slidedrift-com/authentication/slidedrift-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slidedrift-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/slidedrift-com/security/slidedrift-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slidedrift-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slidedrift-com/security/slidedrift-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slidedrift-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slidedrift.com/
created: '2026-11-24'
description: SlideDrift is a SaaS platform that helps professionals, founders, consultants, agencies, and teams turn notes, articles, and ideas into polished LinkedIn carousel posts. It provides tools for creating, editing, branding, exporting, and scheduling LinkedIn content, with AI integration and a visual content studio. Operated by Wu Wei Ltd, registered in Cyprus, SlideDrift offers public documentation, pricing, privacy terms, and support routes, enabling users to efficiently produce on‑brand LinkedIn posts at scale.
image: https://slidedrift.com/og-image.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: slidedrift-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: slidedrift-com-json-rpc-response
- name: McpServerManifest
  property_count: 7
  slug: slidedrift-com-mcp-server-manifest
- name: OpenApiDocument
  property_count: 7
  slug: slidedrift-com-open-api-document
- name: ProtectedResourceMetadata
  property_count: 3
  slug: slidedrift-com-protected-resource-metadata
jsonld:
- class_count: 7
  name: Slidedrift Com Context
  property_count: 30
  slug: slidedrift-com-context
layout: provider
modified: '2026-11-24'
name: SlideDrift
nav: Providers
network: true
overview: 'SlideDrift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Discovery API, MCP API, Openapi.json API, and 1 more. Tagged areas include Company, Software-as-a-Service, LinkedIn, Content Creation, and Automation.


  The SlideDrift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SlideDrift''s developer surface includes changelog, support, pricing, documentation, engineering blog, getting-started guide, API reference, and 25 more developer resources.'
plans:
- name: SlideDrift Plans Pricing
  plan_count: 3
  slug: slidedrift-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SlideDrift API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: slidedrift-com-rules
scopes:
- name: SlideDrift Scopes
  scope_count: 0
  slug: slidedrift-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.91
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 46.5
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SlideDrift Authentication
  slug: slidedrift-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SlideDrift Domain Security
  slug: slidedrift-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SlideDrift Vulnerability Disclosure
  slug: slidedrift-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: slidedrift-com
tags:
- Company
- Software-as-a-Service
- LinkedIn
- Content Creation
- Automation
website: https://slidedrift.com/
---
