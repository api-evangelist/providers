---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.clinkforge.com
  baseurl_source: declared
  description: 'Pay-per-call HTTP API for government and civic data products over x402: every product lives at GET /v1/p/<slug> on api.clinkforge.com and an unpaid request returns 402 Payment Required with the price '
  name: Clink Forge API
  slug: clinkforge-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/clinkforge-com/plans/clinkforge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clinkforge-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clinkforge-com/rules/clinkforge-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clinkforge-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clinkforge-com/json-ld/clinkforge-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clinkforge-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clinkforge-com/vocabulary/clinkforge-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clinkforge-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clinkforge-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clinkforge-com/data-model/clinkforge-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clinkforge-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/clinkforge-com/conventions/clinkforge-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clinkforge-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/clinkforge-com/conventions/clinkforge-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clinkforge-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clinkforge-com/authentication/clinkforge-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clinkforge-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/clinkforge-com/lifecycle/clinkforge-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clinkforge-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clinkforge-com/errors/clinkforge-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clinkforge-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clinkforge-com/conformance/clinkforge-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clinkforge-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/clinkforge-com/overlays/clinkforge-com-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clinkforge-com-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/clinkforge-com/mcp/clinkforge-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clinkforge-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clinkforge-com/mcp/clinkforge-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clinkforge-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/clinkforge-com/hosts/clinkforge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clinkforge-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/clinkforge-com/integrations/clinkforge-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clinkforge-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clinkforge-com/vendors/clinkforge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clinkforge-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clinkforge-com/security/clinkforge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinkforge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clinkforge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://clinkforge.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/ClinkFoundry/clink-forge-quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClinkFoundry
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clinkforge.com/privacy/
- group: other
  href: https://artifacts.apis.io/clinkforge-com/privacy/clinkforge-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clinkforge-com-privacy-policy.yml
created: '2026-11-04'
description: 'Clink Forge is an autonomous data foundry selling machine-purchasable government and civic data products over the x402 HTTP payment protocol: no account, no API key and no subscription. An agent GETs a product endpoint on api.clinkforge.com, receives a 402 Payment Required price quote, pays $0.001-$0.05 per call in USDC on Base, and gets the data with a provenance chain back to the government source (CISA, FDA, CPSC, etc.) and an Ed25519 attestation. It is also reachable as a remote MCP server (com.clinkforge/clink-forge in the official MCP Registry).'
image: https://clinkforge.com/og.png
json_schemas:
- name: GetV1PKevStatusByCveResponse
  property_count: 3
  slug: clinkforge-com-get-v1-pkev-status-by-cve-response
jsonld:
- class_count: 1
  name: Clinkforge Com Context
  property_count: 3
  slug: clinkforge-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.clinkforge.com; 3 tools listed.
  name: Clink Forge MCP Server
  slug: com-clinkforge-clink-forge
modified: '2026-11-04'
name: Clink Forge
nav: Providers
network: true
overview: 'Clink Forge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government Data, Open Data, x402, and Payments.


  The Clink Forge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clink Forge''s developer surface includes authentication, documentation, getting-started guide, and 22 more developer resources.'
plans:
- name: Clink Forge Plans Pricing
  plan_count: 8
  slug: clinkforge-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Clink Forge Rate Limits
  slug: clinkforge-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Clink Forge API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: clinkforge-com-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 13.3
      score: 15.0
      weight: 0.15
    base: 31.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.48
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 19.9
    developer_ergonomics: 34.3
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clink Forge Authentication
  slug: clinkforge-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Clink Forge Domain Security
  slug: clinkforge-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: buy-kev-status
  slug: clinkforge-com-buy-kev-status
  url: https://artifacts.apis.io/clinkforge-com/skills/clinkforge-com-buy-kev-status.md
slug: clinkforge-com
tags:
- Company
- Government Data
- Open Data
- x402
- Payments
- MCP
- AI Agents
- Data Provenance
- Cryptocurrency
website: https://clinkforge.com/
---
