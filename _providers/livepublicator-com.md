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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: LivePublicator Agentic Access
  operation_count: 5
  slug: livepublicator-com-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://livepublicator.com/api/v1
  baseurl_source: declared
  description: The Credits API from LivePublicator — 1 operation(s) for credits.
  name: LivePublicator Credits API
  slug: livepublicator-com-credits-api
- baseURL: https://livepublicator.com/api/v1
  baseurl_source: declared
  description: The Releases API from LivePublicator — 3 operation(s) for releases.
  name: LivePublicator Releases API
  slug: livepublicator-com-releases-api
artifact_total: 13
asyncapis:
- description: ''
  name: Livepublicator Com Webhooks
  slug: livepublicator-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/livepublicator-com/capabilities/livepublicator-com-capability-edges.yml
  title: LivePublicator Business Capability Map
  type: CapabilityMap
  url: capabilities/livepublicator-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/livepublicator-com/agentic-access/livepublicator-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/livepublicator-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/livepublicator-com/plans/livepublicator-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livepublicator-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/livepublicator-com/rules/livepublicator-com-rules.yml
  title: ''
  type: Spectral
  url: rules/livepublicator-com-rules.yml
- group: design
  href: https://artifacts.apis.io/livepublicator-com/json-ld/livepublicator-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/livepublicator-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/livepublicator-com/vocabulary/livepublicator-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/livepublicator-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/livepublicator-com/asyncapi/livepublicator-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/livepublicator-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/livepublicator-com/data-model/livepublicator-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/livepublicator-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/livepublicator-com/conventions/livepublicator-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/livepublicator-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/livepublicator-com/conventions/livepublicator-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/livepublicator-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/livepublicator-com/security/livepublicator-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/livepublicator-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/livepublicator-com/errors/livepublicator-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/livepublicator-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/livepublicator-com/conformance/livepublicator-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livepublicator-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/livepublicator-com/llms/livepublicator-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livepublicator-com-llms.txt
- group: build
  href: https://artifacts.apis.io/livepublicator-com/mcp/livepublicator-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/livepublicator-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/livepublicator-com/mcp/livepublicator-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/livepublicator-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/livepublicator-com/well-known/livepublicator-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livepublicator-com-security.txt
- group: agent
  href: https://artifacts.apis.io/livepublicator-com/well-known/livepublicator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livepublicator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/livepublicator-com/hosts/livepublicator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livepublicator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/livepublicator-com/vendors/livepublicator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livepublicator-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/livepublicator-com/packages/livepublicator-com-packages.yml
  title: ''
  type: SDKs
  url: packages/livepublicator-com-packages.yml
- group: build
  href: https://artifacts.apis.io/livepublicator-com/packages/livepublicator-com-packages.yml
  title: ''
  type: Packages
  url: packages/livepublicator-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livepublicator.com/terms
- group: operate
  title: ''
  type: Support
  url: https://livepublicator.com/help/connect-ai-assistant
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livepublicator.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://livepublicator.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://livepublicator.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://livepublicator.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://livepublicator.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://livepublicator.com/docs/api
- group: auth
  href: https://artifacts.apis.io/livepublicator-com/authentication/livepublicator-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livepublicator-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/livepublicator-com/security/livepublicator-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/livepublicator-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/livepublicator-com/security/livepublicator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livepublicator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livepublicator.com/
created: '2026-11-17'
description: LivePublicator provides a platform for companies to publish press releases that are structured for people, search engines and AI assistants. It offers pricing starting at $9 for a first release and additional services such as wider news‑site distribution and branded company newsrooms.
image: https://livepublicator.com/og/livepublicator-2026-09.png
json_schemas:
- name: Credits
  property_count: 6
  slug: livepublicator-com-credits
- name: Release
  property_count: 13
  slug: livepublicator-com-release
jsonld:
- class_count: 4
  name: Livepublicator Com Context
  property_count: 24
  slug: livepublicator-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at livepublicator.com requiring OAuth.
  name: LivePublicator MCP Server
  slug: livepublicator-com-mcp-yml
modified: '2026-11-17'
name: LivePublicator
nav: Providers
network: true
overview: 'LivePublicator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Credits API and Releases API. Tagged areas include Press Releases, AI‑ready publishing, Company newsroom, and Content Publishing.


  The LivePublicator catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LivePublicator''s developer surface includes support, pricing, documentation, API reference, authentication, and 29 more developer resources.'
plans:
- name: LivePublicator Plans Pricing
  plan_count: 10
  slug: livepublicator-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: LivePublicator API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: livepublicator-com-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.88
  coverage:
    artifact_dirs: 26
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 48.8
    discoverability: 78.3
    operational_transparency: 16.7
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/livepublicator-com/livepublicator-com-2026-12-08T225007.png
security:
- kind: authentication
  name: LivePublicator Authentication
  slug: livepublicator-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LivePublicator Domain Security
  slug: livepublicator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LivePublicator Vulnerability Disclosure
  slug: livepublicator-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: livepublicator-com
tags:
- Press Releases
- AI‑ready publishing
- Company newsroom
- Content Publishing
website: https://livepublicator.com/
---
