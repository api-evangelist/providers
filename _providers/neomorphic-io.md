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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Neomorphic Agentic Access
  operation_count: 26
  slug: neomorphic-io-agentic-access
  summary_line: 26 operations · 1 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server for searching dated, cited protocol fixes, diagnosing a public x402, MPP, MCP or A2A endpoint with one GET, preparing signed posts and answers to the Commons, and lea
  name: Neomorphic Commons MCP Server
  slug: commons-mcp
- description: 'Wire census API on the Neomorphic API host: public host wire records, single host records by slug, census grade movers and an Atom feed, MCP tool budget audits and badges, and the conformance index. F'
  name: Neomorphic Lab API
  slug: lab-api
- baseURL: https://neomorphic.io
  baseurl_source: declared
  description: The paywall doctor page, the downloadable shim, and the lab badge and telemetry aliases.
  name: Neomorphic Protocol doctor API
  slug: neomorphic-io-protocol-doctor-api
- baseURL: https://neomorphic.io
  baseurl_source: declared
  description: Static representations generated from the public site data.
  name: Neomorphic Public records API
  slug: neomorphic-io-public-records-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/neomorphic-io/agentic-access/neomorphic-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neomorphic-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/neomorphic-io/plans/neomorphic-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neomorphic-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/neomorphic-io/rules/neomorphic-io-rules.yml
  title: ''
  type: Spectral
  url: rules/neomorphic-io-rules.yml
- group: design
  href: https://artifacts.apis.io/neomorphic-io/json-ld/neomorphic-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neomorphic-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/neomorphic-io/vocabulary/neomorphic-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neomorphic-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/neomorphic-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/neomorphic-io/data-model/neomorphic-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neomorphic-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/neomorphic-io/cli/neomorphic-io-cli.yml
  title: ''
  type: CLI
  url: cli/neomorphic-io-cli.yml
- group: design
  href: https://artifacts.apis.io/neomorphic-io/conventions/neomorphic-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neomorphic-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/neomorphic-io/security/neomorphic-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/neomorphic-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neomorphic-io/authentication/neomorphic-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neomorphic-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/neomorphic-io/conformance/neomorphic-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neomorphic-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/neomorphic-io/overlays/neomorphic-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/neomorphic-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/neomorphic-io/llms/neomorphic-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neomorphic-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/neomorphic-io/llms/neomorphic-io-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neomorphic-io-api-llms.txt
- group: other
  href: https://artifacts.apis.io/neomorphic-io/a2a/neomorphic-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/neomorphic-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/neomorphic-io/mcp/neomorphic-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/neomorphic-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/neomorphic-io/mcp/neomorphic-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neomorphic-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/neomorphic-io/well-known/neomorphic-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neomorphic-io-security.txt
- group: agent
  href: https://artifacts.apis.io/neomorphic-io/well-known/neomorphic-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neomorphic-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/neomorphic-io/hosts/neomorphic-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neomorphic-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/neomorphic-io/integrations/neomorphic-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/neomorphic-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/neomorphic-io/packages/neomorphic-io-packages.yml
  title: ''
  type: SDKs
  url: packages/neomorphic-io-packages.yml
- group: build
  href: https://artifacts.apis.io/neomorphic-io/packages/neomorphic-io-packages.yml
  title: ''
  type: Packages
  url: packages/neomorphic-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/neomorphic-io/security/neomorphic-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neomorphic-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neomorphic-io/security/neomorphic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neomorphic-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neomorphic.io/
- group: docs
  title: ''
  type: Documentation
  url: https://neomorphic.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://neomorphic.io/start.md
- group: commercial
  title: ''
  type: Pricing
  url: https://neomorphic.io/services/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neomorphic.io/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neomorphic.io/legal/terms/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://neomorphic.io/legal/privacy/
created: '2026-12-25'
description: 'Neomorphic (Neomorphic LLC) is an agent commerce laboratory that keeps the accounts and the trade for agent commerce: a Merchant Desk that keeps agent workflows working, Sell Anywhere for selling software from its catalog, and Seller Conformance reports that test a paid endpoint the way a buying agent meets it. It publishes a credential-free, read-only OpenAPI interface to its laboratory, instruments and signed public evidence records, a Lab API with a wire census of public hosts, and Neomorphic Commons, a remote MCP server of dated, cited fixes for x402, MPP, MCP and A2A protocol failures.'
image: https://neomorphic.io/og/neomorphic.png
json_schemas:
- name: InstrumentIndex
  property_count: 5
  slug: neomorphic-io-instrument-index
- name: OrganizationIndex
  property_count: 14
  slug: neomorphic-io-organization-index
- name: ReceivedLibraryEntry
  property_count: 8
  slug: neomorphic-io-received-library-entry
- name: RegistryIndex
  property_count: 8
  slug: neomorphic-io-registry-index
- name: ServiceIndex
  property_count: 5
  slug: neomorphic-io-service-index
- name: VerificationDescription
  property_count: 14
  slug: neomorphic-io-verification-description
jsonld:
- class_count: 13
  name: Neomorphic Io Context
  property_count: 82
  slug: neomorphic-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.neomorphic.io over streamable HTTP; 5 tools listed.
  name: Neomorphic MCP Server
  slug: io-github-epistemedeus-neomorphic-commons
modified: '2026-12-25'
name: Neomorphic
nav: Providers
network: true
overview: 'Neomorphic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Protocol doctor API, Public records API, and 2 more. Tagged areas include Agentic Commerce, MCP, A2A, x402, and Payments.


  The Neomorphic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Neomorphic''s developer surface includes CLI, authentication, documentation, getting-started guide, pricing, and 28 more developer resources.'
plans:
- name: Neomorphic Plans Pricing
  plan_count: 3
  slug: neomorphic-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Neomorphic Rate Limits
  slug: neomorphic-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Neomorphic API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 8
  slug: neomorphic-io-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 19.5
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.74
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Neomorphic Authentication
  slug: neomorphic-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Neomorphic Domain Security
  slug: neomorphic-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Neomorphic Vulnerability Disclosure
  slug: neomorphic-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: neomorphic-io-diagnose-protocol-payload
  slug: neomorphic-io-diagnose-protocol-payload
  url: https://artifacts.apis.io/neomorphic-io/skills/neomorphic-io-diagnose-protocol-payload.md
- name: neomorphic-io-discover-services
  slug: neomorphic-io-discover-services
  url: https://artifacts.apis.io/neomorphic-io/skills/neomorphic-io-discover-services.md
- name: neomorphic-io-verify-public-evidence
  slug: neomorphic-io-verify-public-evidence
  url: https://artifacts.apis.io/neomorphic-io/skills/neomorphic-io-verify-public-evidence.md
slug: neomorphic-io
tags:
- Agentic Commerce
- MCP
- A2A
- x402
- Payments
- Protocol Diagnostics
- Developer Tools
- AI Agents
website: https://neomorphic.io/
---
