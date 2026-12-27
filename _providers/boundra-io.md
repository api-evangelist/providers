---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Boundra Agentic Access
  operation_count: 8
  slug: boundra-io-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 2
apis:
- description: Hosted multi-tenant streamable-HTTP MCP server exposing evaluate_payment, reservation settle/release, policy publishing and revocation, spend reports, audit trail and policy templates; also installabl
  name: Boundra MCP Server
  slug: boundra-mcp-server
- baseURL: https://api.boundra.io
  baseurl_source: declared
  description: The Evaluate API from Boundra, for evaluate.
  name: Boundra Evaluate API
  slug: boundra-io-evaluate-api
- baseURL: https://api.boundra.io
  baseurl_source: declared
  description: The Evaluations API from Boundra, for evaluations.
  name: Boundra Evaluations API
  slug: boundra-io-evaluations-api
- baseURL: https://api.boundra.io
  baseurl_source: declared
  description: The Revenue API from Boundra, for revenue.
  name: Boundra Revenue API
  slug: boundra-io-revenue-api
- baseURL: https://api.boundra.io
  baseurl_source: declared
  description: The Verdict Key API from Boundra, for verdict key.
  name: Boundra Verdict Key API
  slug: boundra-io-verdict-key-api
- baseURL: https://api.boundra.io
  baseurl_source: declared
  description: The .well Known API from Boundra, for .well known.
  name: Boundra .well Known API
  slug: boundra-io-well-known-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/boundra-io/agentic-access/boundra-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boundra-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/boundra-io/plans/boundra-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boundra-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boundra-io/rules/boundra-io-rules.yml
  title: ''
  type: Spectral
  url: rules/boundra-io-rules.yml
- group: design
  href: https://artifacts.apis.io/boundra-io/json-ld/boundra-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/boundra-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/boundra-io/vocabulary/boundra-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boundra-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/boundra-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/boundra-io/data-model/boundra-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boundra-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/boundra-io/cli/boundra-io-cli.yml
  title: ''
  type: CLI
  url: cli/boundra-io-cli.yml
- group: design
  href: https://artifacts.apis.io/boundra-io/conventions/boundra-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/boundra-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/boundra-io/conventions/boundra-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boundra-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/boundra-io/sandbox/boundra-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/boundra-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/boundra-io/authentication/boundra-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boundra-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/boundra-io/errors/boundra-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boundra-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/boundra-io/conformance/boundra-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boundra-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/boundra-io/mcp/boundra-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/boundra-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/boundra-io/hosts/boundra-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/boundra-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/boundra-io/integrations/boundra-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/boundra-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/boundra-io/vendors/boundra-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/boundra-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/boundra-io/packages/boundra-io-packages.yml
  title: ''
  type: SDKs
  url: packages/boundra-io-packages.yml
- group: build
  href: https://artifacts.apis.io/boundra-io/packages/boundra-io-packages.yml
  title: ''
  type: Packages
  url: packages/boundra-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/boundra-io/security/boundra-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boundra-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boundra.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/gobeyondfj-cmd/boundra/blob/main/docs/INTEGRATION.md
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/gobeyondfj-cmd/boundra
- group: docs
  title: ''
  type: APIReference
  url: https://api.boundra.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://boundra.io/#pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@boundra.io
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/gobeyondfj-cmd/boundra#readme
created: '2026-12-24'
description: 'Boundra is a payment approval gateway for AI agents: a non-custodial policy decision point an agent consults before signing any payment. Each payment intent passes stacked platform red lines, a wallet-signed user policy, per-agent rules and an optional single-use mandate, and the strictest verdict wins: ALLOW proceeds, DENY aborts before signature, ASK returns a challenge the owner signs. Every verdict carries a signed, offline-verifiable credential. Boundra ships a hosted evaluation API that is itself an x402 merchant, a remote MCP server at api.boundra.io/mcp, and an Apache-2.0 open-core client, CLI and stdio MCP package.'
image: https://boundra.io/boundra-icon.png
jsonld:
- class_count: 2
  name: Boundra Io Context
  property_count: 6
  slug: boundra-io-context
layout: provider
mcp_servers:
- description: 'Boundra''s payment approval gateway as an MCP server. Agents call evaluate_payment before signing any payment and receive ALLOW, ASK or DENY; owners manage wallet-signed policies, spend reports, audit '
  name: Boundra MCP Server
  slug: boundra-mcp-server
modified: '2026-12-24'
name: Boundra
nav: Providers
network: true
overview: 'Boundra publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Evaluate API, Evaluations API, Revenue API, and 3 more. Tagged areas include Company, Payments, AI Agents, Agentic Payments, and x402.


  The Boundra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Boundra''s developer surface includes CLI, sandbox, authentication, documentation, API reference, pricing, support, and 21 more developer resources.'
plans:
- name: Boundra Plans Pricing
  plan_count: 3
  slug: boundra-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Boundra Rate Limits
  slug: boundra-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Boundra API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: boundra-io-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.23
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 55.0
    developer_ergonomics: 74.4
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Boundra Authentication
  slug: boundra-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Boundra Domain Security
  slug: boundra-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: boundra-io-evaluate-and-settle-payment
  slug: boundra-io-evaluate-and-settle-payment
  url: https://artifacts.apis.io/boundra-io/skills/boundra-io-evaluate-and-settle-payment.md
- name: boundra-payment-policy
  slug: boundra-io-payment-policy
  url: https://artifacts.apis.io/boundra-io/skills/boundra-io-payment-policy.md
slug: boundra-io
tags:
- Company
- Payments
- AI Agents
- Agentic Payments
- x402
- MCP
- Policy
- Authorization
- Open Source
website: https://boundra.io/
---
