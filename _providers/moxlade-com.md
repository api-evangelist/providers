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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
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
    mcp_server: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Moxlade Agentic Access
  operation_count: 2
  slug: moxlade-com-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://buyer.moxlade.com
  baseurl_source: declared
  description: The Ext API from Moxlade — 1 operation(s) for ext.
  name: Moxlade Ext API
  slug: moxlade-com-ext-api
- baseURL: https://buyer.moxlade.com
  baseurl_source: declared
  description: The Mcp API from Moxlade — 1 operation(s) for mcp.
  name: Moxlade MCP API
  slug: moxlade-com-mcp-api
artifact_total: 9
asyncapis:
- description: ''
  name: Moxlade Com Webhooks
  slug: moxlade-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/moxlade-com/capabilities/moxlade-com-capability-edges.yml
  title: Moxlade Business Capability Map
  type: CapabilityMap
  url: capabilities/moxlade-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/moxlade-com/agentic-access/moxlade-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moxlade-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/moxlade-com/rules/moxlade-com-rules.yml
  title: ''
  type: Spectral
  url: rules/moxlade-com-rules.yml
- group: design
  href: https://artifacts.apis.io/moxlade-com/json-ld/moxlade-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moxlade-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/moxlade-com/vocabulary/moxlade-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moxlade-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/moxlade-com/asyncapi/moxlade-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moxlade-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/moxlade-com/data-model/moxlade-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moxlade-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/moxlade-com/changelog/moxlade-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moxlade-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/moxlade-com/conventions/moxlade-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moxlade-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/moxlade-com/authentication/moxlade-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moxlade-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/moxlade-com/errors/moxlade-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moxlade-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moxlade-com/conformance/moxlade-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moxlade-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moxlade-com/llms/moxlade-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moxlade-com-llms.txt
- group: other
  href: https://artifacts.apis.io/moxlade-com/a2a/moxlade-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/moxlade-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/moxlade-com/well-known/moxlade-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moxlade-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/moxlade-com/hosts/moxlade-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moxlade-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/moxlade-com/vendors/moxlade-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moxlade-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://buyer.moxlade.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://buyer.moxlade.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/moxlade-com/scopes/moxlade-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moxlade-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/moxlade-com/security/moxlade-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moxlade-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moxlade.com/
- group: docs
  title: ''
  type: Documentation
  url: https://moxlade.com/guides/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moxlade.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moxlade.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://moxlade.com/
- group: docs
  title: ''
  type: APIReference
  url: https://buyer.moxlade.com/docs/tools
created: '2026-11-18'
description: 'moxlade-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://moxlade.com/og.png
jsonld:
- class_count: 27
  name: Moxlade Com Context
  property_count: 100
  slug: moxlade-com-context
layout: provider
modified: '2026-11-18'
name: Moxlade
nav: Providers
network: true
overview: 'Moxlade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Ext API and MCP API. Tagged areas include Upwork data, Freelancer data, Buyer Intelligence, Data Marketplace, and Apify actors.


  The Moxlade catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Moxlade''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, API reference, and 21 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Moxlade API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: moxlade-com-rules
scopes:
- name: Moxlade Scopes
  scope_count: 4
  slug: moxlade-com-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.09
  coverage:
    artifact_dirs: 26
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Moxlade Authentication
  slug: moxlade-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Moxlade Domain Security
  slug: moxlade-com-domain-security
  summary_line: TLSv1.3
slug: moxlade-com
tags:
- Upwork data
- Freelancer data
- Buyer Intelligence
- Data Marketplace
- Apify actors
website: https://moxlade.com/
---
