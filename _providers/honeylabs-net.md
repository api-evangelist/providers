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
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: HoneyLabs Agentic Access
  operation_count: 18
  slug: honeylabs-net-agentic-access
  summary_line: 18 operations · 1 acting
api_count: 1
apis:
- baseURL: https://honeylabs.net
  baseurl_source: declared
  description: Submit a list of addresses.
  name: HoneyLabs Bulk API
  slug: honeylabs-net-bulk-api
- baseURL: https://honeylabs.net
  baseurl_source: declared
  description: Cheaper. Ask for many things at once.
  name: HoneyLabs Lists API
  slug: honeylabs-net-lists-api
- baseURL: https://honeylabs.net
  baseurl_source: declared
  description: One address, ASN, port or CVE.
  name: HoneyLabs Reports API
  slug: honeylabs-net-reports-api
- baseURL: https://honeylabs.net
  baseurl_source: declared
  description: 'About the service itself: plans and limits.'
  name: HoneyLabs Service API
  slug: honeylabs-net-service-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/honeylabs-net/capabilities/honeylabs-net-capability-edges.yml
  title: HoneyLabs Business Capability Map
  type: CapabilityMap
  url: capabilities/honeylabs-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/honeylabs-net/agentic-access/honeylabs-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/honeylabs-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/honeylabs-net/plans/honeylabs-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/honeylabs-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/honeylabs-net/rules/honeylabs-net-rules.yml
  title: ''
  type: Spectral
  url: rules/honeylabs-net-rules.yml
- group: design
  href: https://artifacts.apis.io/honeylabs-net/json-ld/honeylabs-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/honeylabs-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/honeylabs-net/vocabulary/honeylabs-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/honeylabs-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/honeylabs-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/honeylabs-net/data-model/honeylabs-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/honeylabs-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/honeylabs-net/security/honeylabs-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/honeylabs-net-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/honeylabs-net/errors/honeylabs-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/honeylabs-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/honeylabs-net/conformance/honeylabs-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/honeylabs-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/honeylabs-net/llms/honeylabs-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honeylabs-net-llms.txt
- group: other
  href: https://artifacts.apis.io/honeylabs-net/a2a/honeylabs-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/honeylabs-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/honeylabs-net/mcp/honeylabs-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/honeylabs-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/honeylabs-net/well-known/honeylabs-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/honeylabs-net-security.txt
- group: agent
  href: https://artifacts.apis.io/honeylabs-net/well-known/honeylabs-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honeylabs-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/honeylabs-net/hosts/honeylabs-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honeylabs-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/honeylabs-net/vendors/honeylabs-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honeylabs-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honeylabs.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honeylabs.net/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/honeylabshq
- group: auth
  href: https://artifacts.apis.io/honeylabs-net/authentication/honeylabs-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/honeylabs-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/honeylabs-net/security/honeylabs-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/honeylabs-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/honeylabs-net/security/honeylabs-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeylabs-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honeylabs.net/
- group: docs
  title: ''
  type: Documentation
  url: https://honeylabs.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://honeylabs.net/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://honeylabs.net/lookup
- group: commercial
  title: ''
  type: Pricing
  url: https://honeylabs.net/pricing
- group: company
  title: ''
  type: Blog
  url: https://honeylabs.net/blog
created: '2026-11-11'
description: HoneyLabs records the scans, exploit requests and client fingerprints that reach its honeypot sensors. It offers free address lookups, feeds for MISP or SIEM, and an MCP server for AI assistants. The service provides REST API (OpenAPI 3.1), TAXII 2.1, and IOC feeds, supporting threat intelligence and security research.
image: https://honeylabs.net/og-image.png?v=2
json_schemas:
- name: AsnReport
  property_count: 7
  slug: honeylabs-net-asn-report
- name: CveDetail
  property_count: 25
  slug: honeylabs-net-cve-detail
- name: CveList
  property_count: 4
  slug: honeylabs-net-cve-list
- name: EnrichPreview
  property_count: 6
  slug: honeylabs-net-enrich-preview
- name: IpReport
  property_count: 21
  slug: honeylabs-net-ip-report
- name: PlanCatalog
  property_count: 5
  slug: honeylabs-net-plan-catalog
jsonld:
- class_count: 17
  name: Honeylabs Net Context
  property_count: 102
  slug: honeylabs-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.honeylabs.net requiring an API key.
  name: HoneyLabs MCP Server
  slug: honeylabs-net-mcp-yml
modified: '2026-11-11'
name: HoneyLabs
nav: Providers
network: true
overview: 'HoneyLabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bulk API, Lists API, Reports API, and 1 more. Tagged areas include Honeypot, Threat Intelligence, MCP, and Open Source.


  The HoneyLabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HoneyLabs'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: HoneyLabs Plans Pricing
  plan_count: 5
  slug: honeylabs-net-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: HoneyLabs API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 5
  slug: honeylabs-net-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 48.1
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/honeylabs-net/honeylabs-net-2026-12-08T214947.png
security:
- kind: authentication
  name: HoneyLabs Authentication
  slug: honeylabs-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HoneyLabs Domain Security
  slug: honeylabs-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HoneyLabs Vulnerability Disclosure
  slug: honeylabs-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: honeylabs-net
tags:
- Honeypot
- Threat Intelligence
- MCP
- Open Source
website: https://honeylabs.net/
---
