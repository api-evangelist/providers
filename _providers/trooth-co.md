---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Trooth Agentic Access
  operation_count: 13
  slug: trooth-co-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- baseURL: https://trooth.co
  baseurl_source: declared
  description: The Legal API from Trooth, for legal.
  name: Trooth Legal API
  slug: trooth-co-legal-api
- baseURL: https://trooth.co
  baseurl_source: declared
  description: The Mobile API from Trooth, for mobile.
  name: Trooth Mobile API
  slug: trooth-co-mobile-api
- baseURL: https://trooth.co
  baseurl_source: declared
  description: The Network API from Trooth, for network.
  name: Trooth Network API
  slug: trooth-co-network-api
- baseURL: https://trooth.co
  baseurl_source: declared
  description: The Problems API from Trooth, for problems.
  name: Trooth Problems API
  slug: trooth-co-problems-api
- baseURL: https://trooth.co
  baseurl_source: declared
  description: The Public Mesh API from Trooth, for public mesh.
  name: Trooth Public Mesh API
  slug: trooth-co-public-mesh-api
- baseURL: https://trooth.co
  baseurl_source: declared
  description: The Version API from Trooth, for version.
  name: Trooth Version API
  slug: trooth-co-version-api
artifact_total: 22
asyncapis:
- description: ''
  name: Trooth Co Webhooks
  slug: trooth-co-webhooks
common:
- group: other
  href: https://artifacts.apis.io/trooth-co/capabilities/trooth-co-capability-edges.yml
  title: Trooth Business Capability Map
  type: CapabilityMap
  url: capabilities/trooth-co-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/trooth-co/well-known/trooth-co-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trooth-co-trust-security.txt
- group: agent
  href: https://artifacts.apis.io/trooth-co/agentic-access/trooth-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trooth-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trooth-co/rules/trooth-co-rules.yml
  title: ''
  type: Spectral
  url: rules/trooth-co-rules.yml
- group: design
  href: https://artifacts.apis.io/trooth-co/json-ld/trooth-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trooth-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/trooth-co/vocabulary/trooth-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trooth-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trooth-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trooth-co/asyncapi/trooth-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trooth-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trooth-co/data-model/trooth-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trooth-co-data-model.yml
- group: build
  href: https://artifacts.apis.io/trooth-co/cli/trooth-co-cli.yml
  title: ''
  type: CLI
  url: cli/trooth-co-cli.yml
- group: design
  href: https://artifacts.apis.io/trooth-co/conventions/trooth-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trooth-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/trooth-co/conventions/trooth-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trooth-co-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trooth.co/
- group: auth
  href: https://artifacts.apis.io/trooth-co/authentication/trooth-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trooth-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/trooth-co/errors/trooth-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trooth-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trooth-co/conformance/trooth-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trooth-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trooth-co/llms/trooth-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trooth-co-llms.txt
- group: other
  href: https://artifacts.apis.io/trooth-co/a2a/trooth-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trooth-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/trooth-co/mcp/trooth-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trooth-co-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trooth-co/well-known/trooth-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trooth-co-security.txt
- group: agent
  href: https://artifacts.apis.io/trooth-co/well-known/trooth-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trooth-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/trooth-co/hosts/trooth-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trooth-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/trooth-co/vendors/trooth-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trooth-co-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://trooth.co/dashboard/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trooth.co/terms
- group: operate
  title: ''
  type: Support
  url: https://trooth.co/contact/support
- group: auth
  title: ''
  type: Security
  url: https://trooth.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trooth.co/privacy
- group: start
  title: ''
  type: Login
  url: https://trooth.co/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/troothllc
- group: docs
  title: ''
  type: Documentation
  url: https://trooth.co/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://trooth.co/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://trooth.co/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.trooth.co\
- group: docs
  title: ''
  type: APIReference
  url: https://trooth.co/docs/api
- group: auth
  href: https://artifacts.apis.io/trooth-co/security/trooth-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trooth-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trooth-co/security/trooth-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trooth-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trooth-co/security/trooth-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trooth-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trooth.co/
created: '2026-11-27'
description: 'trooth-co is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://trooth.co/opengraph-image
json_schemas:
- name: Trooth Network batch check response, version 1
  property_count: 5
  slug: trooth-co-network-batch
- name: Trooth Network change feed page, version 1
  property_count: 6
  slug: trooth-co-network-changes
- name: NetworkProfileV1
  property_count: 22
  slug: trooth-co-network-profile-v1
- name: Trooth Network discovery response, version 1
  property_count: 8
  slug: trooth-co-network-search
- name: Trooth problem catalog, version 1
  property_count: 5
  slug: trooth-co-problem-catalog
- name: PublicMesh
  property_count: 11
  slug: trooth-co-public-mesh
jsonld:
- class_count: 37
  name: Trooth Co Context
  property_count: 179
  slug: trooth-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.trooth.co.
  name: Trooth MCP Server
  slug: trooth-co-mcp-yml
modified: '2026-11-27'
name: Trooth
nav: Providers
network: true
overview: 'Trooth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Legal API, Mobile API, Network API, and 3 more. Tagged areas include Trust, Infrastructure, Cybersecurity, Artificial Intelligence, and Data.


  The Trooth catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trooth''s developer surface includes CLI, authentication, support, documentation, changelog, getting-started guide, API reference, and 32 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Trooth API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 5
  slug: trooth-co-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.17
      facet: regulatory
      mean: 15.1
      score: 36.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.5
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 69.6
    developer_ergonomics: 59.9
    discoverability: 76.7
    operational_transparency: 35.7
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trooth Authentication
  slug: trooth-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Trooth Domain Security
  slug: trooth-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Trooth Vulnerability Disclosure
  slug: trooth-co-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Trooth Trust Center
  slug: trooth-co-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: trooth-co-lookup-company
  slug: trooth-co-lookup-company
  url: https://artifacts.apis.io/trooth-co/skills/trooth-co-lookup-company.md
slug: trooth-co
tags:
- Trust
- Infrastructure
- Cybersecurity
- Artificial Intelligence
- Data
website: https://trooth.co/
---
