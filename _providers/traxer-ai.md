---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    per_operation_cost_declared: partial
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Traxer Agentic Access
  operation_count: 10
  slug: traxer-ai-agentic-access
  summary_line: 10 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote Streamable-HTTP MCP server exposing the core Traxer tools with the same bearer key as the REST API, plus a zero-auth read-only public MCP endpoint at https://www.traxer.ai/api/public/mcp
  name: Traxer Powersports MCP
  slug: traxer-powersports-mcp
- baseURL: https://www.traxer.ai
  baseurl_source: declared
  description: The Diagnostics API from Traxer, for diagnostics.
  name: Traxer Diagnostics API
  slug: traxer-ai-diagnostics-api
- baseURL: https://www.traxer.ai
  baseurl_source: declared
  description: The Fitment API from Traxer, for fitment.
  name: Traxer Fitment API
  slug: traxer-ai-fitment-api
- baseURL: https://www.traxer.ai
  baseurl_source: declared
  description: The Identity API from Traxer, for identity.
  name: Traxer Identity API
  slug: traxer-ai-identity-api
- baseURL: https://www.traxer.ai
  baseurl_source: declared
  description: The Machines API from Traxer, for machines.
  name: Traxer Machines API
  slug: traxer-ai-machines-api
- baseURL: https://www.traxer.ai
  baseurl_source: declared
  description: The Manuals API from Traxer, for manuals.
  name: Traxer Manuals API
  slug: traxer-ai-manuals-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/traxer-ai/agentic-access/traxer-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traxer-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/traxer-ai/rate-limits/traxer-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/traxer-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/traxer-ai/plans/traxer-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/traxer-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/traxer-ai/rules/traxer-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/traxer-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/traxer-ai/json-ld/traxer-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traxer-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/traxer-ai/vocabulary/traxer-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traxer-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/traxer-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traxer-ai/data-model/traxer-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traxer-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/traxer-ai/conventions/traxer-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/traxer-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/traxer-ai/sandbox/traxer-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/traxer-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/traxer-ai/scopes/traxer-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/traxer-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/traxer-ai/errors/traxer-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traxer-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traxer-ai/conformance/traxer-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traxer-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/traxer-ai/llms/traxer-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traxer-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/traxer-ai/mcp/traxer-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/traxer-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/traxer-ai/mcp/traxer-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/traxer-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/traxer-ai/well-known/traxer-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traxer-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/traxer-ai/hosts/traxer-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/traxer-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/traxer-ai/vendors/traxer-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/traxer-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/traxer-ai/packages/traxer-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/traxer-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/traxer-ai/packages/traxer-ai-packages.yml
  title: ''
  type: Packages
  url: packages/traxer-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/traxer-ai/authentication/traxer-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traxer-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/traxer-ai/security/traxer-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traxer-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.traxer.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.traxer.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.traxer.ai/llms-full.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://www.traxer.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.traxer.ai/?next=%2Fchat
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.traxer.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.traxer.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.traxer.ai/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traxer-ai
- group: company
  title: ''
  type: About
  url: https://www.traxer.ai/about
- group: other
  title: ''
  type: Subprocessors
  url: https://www.traxer.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.traxer.ai/privacy
created: '2026-12-24'
description: Traxer (Traxer Inc., traxer.ai) is an independent powersports technical intelligence platform for ATVs, UTVs, dirt bikes, snowmobiles and personal watercraft. Its Powersports Consequential Truth API and hosted MCP server give software and AI agents deterministic VIN/PIN/HIN machine resolution, verified exact-machine specs, OEM maintenance schedules, consumable and belt part fitment, U.S. CPSC off-road recalls, citation-only manual references and safety-gated diagnostic triage, failing closed rather than guessing. A zero-auth public MCP endpoint and a stdio npm wrapper are also offered, alongside consumer Garage and BuyCheck products.
image: https://www.traxer.ai/assets/traxer-og-card.png
json_schemas:
- name: DiagnosticsReasonMetadata
  property_count: 13
  slug: traxer-ai-diagnostics-reason-metadata
- name: DiagnosticsReasonRequest
  property_count: 13
  slug: traxer-ai-diagnostics-reason-request
- name: DiagnosticsTriageRequest
  property_count: 11
  slug: traxer-ai-diagnostics-triage-request
- name: MachineManualFactsRequest
  property_count: 11
  slug: traxer-ai-machine-manual-facts-request
- name: MachineManualFactsTruthEnvelope
  property_count: 13
  slug: traxer-ai-machine-manual-facts-truth-envelope
- name: ManualsRetrieveRequest
  property_count: 13
  slug: traxer-ai-manuals-retrieve-request
jsonld:
- class_count: 36
  name: Traxer Ai Context
  property_count: 171
  slug: traxer-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.traxer.ai over streamable HTTP requiring an API key; 8 tools listed.
  name: Traxer Powersports MCP
  slug: traxer-powersports-mcp
modified: '2026-12-24'
name: Traxer
nav: Providers
network: true
overview: 'Traxer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Diagnostics API, Fitment API, Identity API, and 3 more. Tagged areas include Company, Power-Sports, Automotive, Vehicle Data, and Diagnostics.


  The Traxer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Traxer''s developer surface includes sandbox, authentication, documentation, pricing, support, and 30 more developer resources.'
plans:
- name: Traxer Plans Pricing
  plan_count: 4
  slug: traxer-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 11
  name: Traxer Rate Limits
  slug: traxer-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Traxer API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 4
  slug: traxer-ai-rules
scopes:
- name: Traxer Scopes
  scope_count: 8
  slug: traxer-ai-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.2
      score: 30.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 30.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Traxer Authentication
  slug: traxer-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Traxer Domain Security
  slug: traxer-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: traxer-ai-diagnose-symptom
  slug: traxer-ai-diagnose-symptom
  url: https://artifacts.apis.io/traxer-ai/skills/traxer-ai-diagnose-symptom.md
- name: traxer-ai-machine-specs-and-maintenance
  slug: traxer-ai-machine-specs-and-maintenance
  url: https://artifacts.apis.io/traxer-ai/skills/traxer-ai-machine-specs-and-maintenance.md
- name: traxer-ai-recall-and-fitment-check
  slug: traxer-ai-recall-and-fitment-check
  url: https://artifacts.apis.io/traxer-ai/skills/traxer-ai-recall-and-fitment-check.md
slug: traxer-ai
tags:
- Company
- Power-Sports
- Automotive
- Vehicle Data
- Diagnostics
- Recalls
- MCP
- AI Agents
website: https://www.traxer.ai/
---
