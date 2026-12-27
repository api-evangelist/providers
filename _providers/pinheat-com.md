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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: PinHeat Agentic Access
  operation_count: 16
  slug: pinheat-com-agentic-access
  summary_line: 16 operations · 5 acting
api_count: 1
apis:
- baseURL: https://pinheat.com/api/v1
  baseurl_source: declared
  description: REST API for Google Maps geo-grid rank scans, review pace, AI answers (ChatGPT, Gemini), prospects and scheduled re-scans, authenticated with a ph_live_ Bearer key.
  name: PinHeat API
  slug: pinheat-api
- description: Remote Streamable HTTP MCP server exposing PinHeat business lookup, scans, review pace, AI answers and prospects as tools for Claude, ChatGPT, Cursor and other clients.
  name: PinHeat MCP Server
  slug: pinheat-mcp
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/pinheat-com/integrations/pinheat-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pinheat-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/pinheat-com/agentic-access/pinheat-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinheat-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pinheat-com/rate-limits/pinheat-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinheat-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pinheat-com/plans/pinheat-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinheat-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinheat-com/rules/pinheat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pinheat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pinheat-com/json-ld/pinheat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pinheat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pinheat-com/vocabulary/pinheat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pinheat-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pinheat-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pinheat-com/data-model/pinheat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinheat-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pinheat-com/conventions/pinheat-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinheat-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pinheat-com/authentication/pinheat-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinheat-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pinheat-com/errors/pinheat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinheat-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pinheat-com/conformance/pinheat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinheat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinheat-com/llms/pinheat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinheat-com-llms.txt
- group: build
  href: https://artifacts.apis.io/pinheat-com/mcp/pinheat-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pinheat-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pinheat-com/mcp/pinheat-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pinheat-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pinheat-com/well-known/pinheat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pinheat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pinheat-com/hosts/pinheat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinheat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinheat-com/vendors/pinheat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinheat-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/pinheat-com/packages/pinheat-com-packages.yml
  title: ''
  type: SDKs
  url: packages/pinheat-com-packages.yml
- group: build
  href: https://artifacts.apis.io/pinheat-com/packages/pinheat-com-packages.yml
  title: ''
  type: Packages
  url: packages/pinheat-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/pinheat-com/security/pinheat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinheat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinheat.com
- group: docs
  title: ''
  type: Documentation
  url: https://pinheat.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://pinheat.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://pinheat.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinheat.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinheat.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://pinheat.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pinheat
created: '2026-12-18'
description: 'PinHeat is a geo-grid Google Maps rank tracker. It runs its own measurements: every pin is a real Google Maps search placed on a grid around a business, and the REST API and remote MCP server let you look up businesses, run geo-grid rank scans, read ranks per grid point and competitors, compare review pace against map leaders, check whether ChatGPT and Gemini name a business, find prospects and schedule re-scans. Priced in prepaid points that never expire.'
image: https://pinheat.com/og.jpg
json_schemas:
- name: AiAnswers
  property_count: 1
  slug: pinheat-com-ai-answers
- name: Place
  property_count: 10
  slug: pinheat-com-place
- name: Prospect
  property_count: 18
  slug: pinheat-com-prospect
- name: ReviewPace
  property_count: 2
  slug: pinheat-com-review-pace
- name: Scan
  property_count: 12
  slug: pinheat-com-scan
- name: ScanSummary
  property_count: 13
  slug: pinheat-com-scan-summary
jsonld:
- class_count: 11
  name: Pinheat Com Context
  property_count: 51
  slug: pinheat-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at pinheat.com requiring an API key; 12 tools listed.
  name: PinHeat MCP server
  slug: pinheat-mcp-server
modified: '2026-12-18'
name: PinHeat
nav: Providers
network: true
overview: 'PinHeat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Local SEO, Google Maps, Rank Tracking, and Geo-Grid.


  The PinHeat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PinHeat''s developer surface includes authentication, documentation, pricing, support, signup flow, and 25 more developer resources.'
plans:
- name: PinHeat Plans Pricing
  plan_count: 4
  slug: pinheat-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: PinHeat Rate Limits
  slug: pinheat-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PinHeat API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: pinheat-com-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 13.2
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.43
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PinHeat Authentication
  slug: pinheat-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PinHeat Domain Security
  slug: pinheat-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: geo-grid-rank-scan
  slug: pinheat-com-geo-grid-rank-scan
  url: https://artifacts.apis.io/pinheat-com/skills/pinheat-com-geo-grid-rank-scan.md
slug: pinheat-com
tags:
- Company
- Local SEO
- Google Maps
- Rank Tracking
- Geo-Grid
- Reviews
- AI Visibility
- MCP
website: https://pinheat.com
---
