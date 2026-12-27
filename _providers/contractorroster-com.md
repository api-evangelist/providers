---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ContractorRoster Agentic Access
  operation_count: 6
  slug: contractorroster-com-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://contractorroster.com
  baseurl_source: declared
  description: Authenticated billing endpoints (top-up, usage).
  name: ContractorRoster Billing API
  slug: contractorroster-com-billing-api
- baseURL: https://contractorroster.com
  baseurl_source: declared
  description: Authenticated paid endpoints. Debits partner balance.
  name: ContractorRoster Contractors API
  slug: contractorroster-com-contractors-api
- baseURL: https://contractorroster.com
  baseurl_source: declared
  description: Public summary endpoints. No auth required.
  name: ContractorRoster Coverage API
  slug: contractorroster-com-coverage-api
- baseURL: https://contractorroster.com
  baseurl_source: declared
  conformant_ops: 2
  description: Public catalog endpoints (states, trades).
  name: ContractorRoster Reference API
  slug: contractorroster-com-reference-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/contractorroster-com/capabilities/contractorroster-com-capability-edges.yml
  title: ContractorRoster Business Capability Map
  type: CapabilityMap
  url: capabilities/contractorroster-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/contractorroster-com/agentic-access/contractorroster-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contractorroster-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/contractorroster-com/rate-limits/contractorroster-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contractorroster-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contractorroster-com/plans/contractorroster-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contractorroster-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contractorroster-com/rules/contractorroster-com-rules.yml
  title: ''
  type: Spectral
  url: rules/contractorroster-com-rules.yml
- group: design
  href: https://artifacts.apis.io/contractorroster-com/json-ld/contractorroster-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contractorroster-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/contractorroster-com/vocabulary/contractorroster-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contractorroster-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/contractorroster-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/contractorroster-com/data-model/contractorroster-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contractorroster-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/contractorroster-com/changelog/contractorroster-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/contractorroster-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/contractorroster-com/conventions/contractorroster-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contractorroster-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/contractorroster-com/lifecycle/contractorroster-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/contractorroster-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contractorroster-com/lifecycle/contractorroster-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contractorroster-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contractorroster-com/errors/contractorroster-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/contractorroster-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/contractorroster-com/errors/contractorroster-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contractorroster-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contractorroster-com/conformance/contractorroster-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contractorroster-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/contractorroster-com/overlays/contractorroster-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/contractorroster-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/contractorroster-com/llms/contractorroster-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contractorroster-com-llms.txt
- group: build
  href: https://artifacts.apis.io/contractorroster-com/mcp/contractorroster-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/contractorroster-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/contractorroster-com/mcp/contractorroster-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contractorroster-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/contractorroster-com/hosts/contractorroster-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contractorroster-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/contractorroster-com/integrations/contractorroster-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/contractorroster-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/contractorroster-com/vendors/contractorroster-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contractorroster-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/contractorroster-com/packages/contractorroster-com-packages.yml
  title: ''
  type: Packages
  url: packages/contractorroster-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/contractorroster-com/authentication/contractorroster-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contractorroster-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contractorroster-com/security/contractorroster-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contractorroster-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contractorroster.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://contractorroster.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://contractorroster.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://contractorroster.com/api/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://contractorroster.com/developers/guide.md
- group: commercial
  title: ''
  type: Pricing
  url: https://contractorroster.com/pricing.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://contractorroster.com/updates
- group: docs
  title: ''
  type: MCPServerDocumentation
  url: https://contractorroster.com/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://contractorroster.com/llms.txt
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/roster-engine
- group: operate
  title: ''
  type: Support
  url: mailto:hello@contractorroster.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contractorroster.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contractorroster.com/privacy
- group: other
  href: https://artifacts.apis.io/contractorroster-com/privacy/contractorroster-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contractorroster-com-privacy-policy.yml
created: '2026-11-04'
description: ContractorRoster (contractorroster.com), a brand of JB Alan LLC, turns fragmented US state contractor-licensing-board datasets into one enriched, queryable database of active licensed contractors (879,000+ records across 34 states and 33 trades per its llms.txt), each with license number, status and dates plus phone, email, website and Google ratings where available. Buyers build territory lists delivered as CSV with pay-per-list-size checkout, or query records programmatically through a REST API (/api/v1, OpenAPI published), an MCP server (/api/mcp) and the roster-engine npm package, priced per record.
image: https://contractorroster.com/opengraph-image.png
json_schemas:
- name: ContractorsDryRunResponse
  property_count: 6
  slug: contractorroster-com-contractors-dry-run-response
- name: ContractorsResponse
  property_count: 7
  slug: contractorroster-com-contractors-response
- name: CoverageResponse
  property_count: 7
  slug: contractorroster-com-coverage-response
- name: StatesResponse
  property_count: 1
  slug: contractorroster-com-states-response
- name: TradesResponse
  property_count: 1
  slug: contractorroster-com-trades-response
- name: UsageResponse
  property_count: 2
  slug: contractorroster-com-usage-response
jsonld:
- class_count: 8
  name: Contractorroster Com Context
  property_count: 40
  slug: contractorroster-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at contractorroster.com over streamable HTTP requiring an API key; 5 tools listed.
  name: ContractorRoster MCP Server
  slug: contractorroster
modified: '2026-11-04'
name: ContractorRoster
nav: Providers
network: true
overview: 'ContractorRoster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing API, Contractors API, Coverage API, and 1 more. Tagged areas include Company, Contractors, Business Data, Licensing Records, and Lead Generation.


  The ContractorRoster catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ContractorRoster''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 33 more developer resources.'
plans:
- name: ContractorRoster Plans Pricing
  plan_count: 7
  slug: contractorroster-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: ContractorRoster Rate Limits
  slug: contractorroster-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: ContractorRoster API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: contractorroster-com-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.85
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ContractorRoster Authentication
  slug: contractorroster-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: ContractorRoster Domain Security
  slug: contractorroster-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: contractorroster-build-contractor-list
  slug: contractorroster-com-build-contractor-list
  url: https://artifacts.apis.io/contractorroster-com/skills/contractorroster-com-build-contractor-list.md
slug: contractorroster-com
tags:
- Company
- Contractors
- Business Data
- Licensing Records
- Lead Generation
- Data Enrichment
- MCP
- Construction
website: https://contractorroster.com/
---
