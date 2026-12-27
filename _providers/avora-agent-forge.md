---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AVORA Agent Forge Agentic Access
  operation_count: 8
  slug: avora-agent-forge-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 2
apis:
- description: Hosted streamable-HTTP MCP server exposing eleven tools across scanning, offers, Solana Pay ordering, settlement verification, and aggregate commerce telemetry. tools/list responds 200 anonymously wit
  name: AVORA Agent Forge MCP Server
  slug: avora-agent-forge-mcp-server
- baseURL: https://avora-agent-forge.netlify.app
  baseurl_source: declared
  description: The Agent API from AVORA Agent Forge — 5 operation(s) for agent.
  name: AVORA Agent Forge Agent API
  slug: avora-agent-forge-agent-api
- baseURL: https://avora-agent-forge.netlify.app
  baseurl_source: declared
  description: Public-data token evidence with mandatory human-review controls.
  name: AVORA Agent Forge Public Evidence API
  slug: avora-agent-forge-public-evidence-api
artifact_total: 15
collections:
- collection_type: open
  name: AVORA Forge Commerce Agent API
  slug: open-avora-agent-forge-agent-api
- collection_type: open
  name: AVORA Public AI Interoperability Public Evidence API
  slug: open-avora-agent-forge-public-evidence-api
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://avora-agent-forge.netlify.app/agent-forge/
- group: docs
  title: ''
  type: Documentation
  url: https://avora-agent-forge.netlify.app/agent-forge/
- group: docs
  title: ''
  type: APIReference
  url: https://avora-agent-forge.netlify.app/agent-forge/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://avora-agent-forge.netlify.app/ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://avora-agent-forge.netlify.app/agent-forge/pricing.json
- group: commercial
  href: https://artifacts.apis.io/avora-agent-forge/plans/avora-agent-forge-plans.yml
  title: ''
  type: Plans
  url: plans/avora-agent-forge-plans.yml
- group: agent
  href: https://artifacts.apis.io/avora-agent-forge/mcp/avora-agent-forge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/avora-agent-forge-mcp.yml
- group: build
  href: https://artifacts.apis.io/avora-agent-forge/mcp/avora-agent-forge-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/avora-agent-forge-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/avora-agent-forge/a2a/avora-agent-forge-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/avora-agent-forge-a2a.yml
- group: agent
  href: https://artifacts.apis.io/avora-agent-forge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/avora-agent-forge/agentic-access/avora-agent-forge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avora-agent-forge-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/avora-agent-forge/llms/avora-agent-forge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avora-agent-forge-llms.txt
- group: agent
  href: https://artifacts.apis.io/avora-agent-forge/well-known/avora-agent-forge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avora-agent-forge-well-known.yml
- group: auth
  href: https://artifacts.apis.io/avora-agent-forge/authentication/avora-agent-forge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avora-agent-forge-authentication.yml
- group: design
  href: https://artifacts.apis.io/avora-agent-forge/conventions/avora-agent-forge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avora-agent-forge-conventions.yml
- group: design
  href: https://artifacts.apis.io/avora-agent-forge/conventions/avora-agent-forge-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/avora-agent-forge-conventions.yml
- group: design
  href: https://artifacts.apis.io/avora-agent-forge/errors/avora-agent-forge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avora-agent-forge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/avora-agent-forge/lifecycle/avora-agent-forge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avora-agent-forge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avora-agent-forge/conformance/avora-agent-forge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avora-agent-forge-conformance.yml
- group: design
  href: https://artifacts.apis.io/avora-agent-forge/data-model/avora-agent-forge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avora-agent-forge-data-model.yml
- group: auth
  href: https://artifacts.apis.io/avora-agent-forge/security/avora-agent-forge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avora-agent-forge-domain-security.yml
- group: design
  href: https://artifacts.apis.io/avora-agent-forge/json-ld/avora-agent-forge-catalog.jsonld
  title: ''
  type: JSONLD
  url: json-ld/avora-agent-forge-catalog.jsonld
- group: other
  href: https://artifacts.apis.io/avora-agent-forge/overlays/avora-agent-forge-commerce-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avora-agent-forge-commerce-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avora-agent-forge/overlays/avora-agent-forge-public-sector-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avora-agent-forge-public-sector-overlay.yaml
created: '2026-07-30'
description: 'AVORA Agent Forge is an evidence-first Solana SPL token risk scanner and public AI interoperability service built for humans, wallets, and autonomous agents. It publishes two OpenAPI 3.1 REST APIs, a hosted streamable-HTTP MCP server whose tools/list responds anonymously with eleven fully-schemad tools, and an A2A agent card with three published skills. Every operation is unauthenticated: there are no accounts, no API keys, and no OAuth. Paid tiers are gated instead by non-custodial, user-signed Solana Pay (USDC) settlement verified on-chain, where the payment reference doubles as the idempotency key. Public-sector assessments return Ed25519 JWS receipts that any third party can verify offline against a published JWKS, and the service ships a voluntary NIST AI RMF alignment profile that explicitly disclaims certification and government approval and requires human review.'
image: https://avora-agent-forge.netlify.app/AVORA.png
jsonld:
- class_count: 0
  name: Avora Agent Forge Catalog Context
  property_count: 0
  slug: avora-agent-forge-catalog
layout: provider
mcp_servers:
- description: Solana token scans, signed assessments, user-approved evidence orders, and verified commerce status.
  name: AVORA Agent Forge MCP Server
  slug: avora-agent-forge
modified: '2026-08-09'
name: AVORA Agent Forge
nav: Providers
network: true
overview: 'AVORA Agent Forge publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Agent API, Public Evidence API, and 1 more. Tagged areas include Blockchain, Cryptocurrency, Solana, Token Risk, and Due Diligence.


  The AVORA Agent Forge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AVORA Agent Forge''s developer surface includes documentation, API reference, getting-started guide, pricing, authentication, and 19 more developer resources.'
plans:
- name: AVORA Agent Forge Plans
  plan_count: 4
  slug: avora-agent-forge-plans
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: AVORA Agent Forge API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: avora-agent-forge-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 19.5
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.34
  coverage:
    artifact_dirs: 26
    catalog_earned: 55.5
    catalog_earned_first_party: 12.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 52.0
    developer_ergonomics: 13.4
    discoverability: 70.0
    operational_transparency: 0.0
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/avora-agent-forge/avora-agent-forge-2026-09-02T144924.png
security:
- kind: authentication
  name: AVORA Agent Forge Authentication
  slug: avora-agent-forge-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: AVORA Agent Forge Domain Security
  slug: avora-agent-forge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Order and collect a paid evidence packet
  slug: avora-agent-forge-buy-signed-evidence
  url: https://artifacts.apis.io/avora-agent-forge/skills/avora-agent-forge-buy-signed-evidence.md
- name: Scan a Solana token for risk
  slug: avora-agent-forge-scan-solana-token
  url: https://artifacts.apis.io/avora-agent-forge/skills/avora-agent-forge-scan-solana-token.md
- name: Obtain and verify a signed public-sector assessment
  slug: avora-agent-forge-verify-signed-assessment
  url: https://artifacts.apis.io/avora-agent-forge/skills/avora-agent-forge-verify-signed-assessment.md
slug: avora-agent-forge
tags:
- Blockchain
- Cryptocurrency
- Solana
- Token Risk
- Due Diligence
- On-chain Evidence
- Fraud Intelligence
- AI Agents
- MCP
- A2A
- Signed Receipts
- Provenance
- Non-custodial Payments
- USDC
- Solana Pay
- Public-sector AI Interoperability
website: https://avora-agent-forge.netlify.app/agent-forge/
---
