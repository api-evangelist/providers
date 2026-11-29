---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: EveBrief Agentic Access
  operation_count: 30
  slug: evebrief-org-agentic-access
  summary_line: 30 operations · 13 acting
api_count: 2
apis:
- description: 'Agent2Agent (A2A) protocol surface: an agent card at https://oracle.evebrief.org/.well-known/agent-card.json (protocolVersion 0.3.0, JSONRPC transport, version 0.1.0, provider "openclaw / evm-lab") ad'
  name: onchain-risk-oracle A2A Agent
  slug: onchain-risk-oracle-a2a-agent
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Healthz API from openclaw / evm-lab — 1 operation(s) for healthz.
  name: openclaw / evm-lab Healthz API
  slug: evebrief-org-healthz-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The .well Known API from openclaw / evm-lab — 3 operation(s) for .well known.
  name: openclaw / evm-lab .well Known API
  slug: evebrief-org-well-known-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Base API from EveBrief — 1 operation(s) for base.
  name: EveBrief Base API
  slug: evebrief-org-base-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Changelog API from EveBrief — 1 operation(s) for changelog.
  name: EveBrief Changelog API
  slug: evebrief-org-changelog-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Check API from EveBrief — 1 operation(s) for check.
  name: EveBrief Check API
  slug: evebrief-org-check-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The EveBrief Risk Oracle (ERO) API from EveBrief — 1 operation(s) for evebrief risk oracle (ero).
  name: EveBrief EveBrief Risk Oracle (ERO) API
  slug: evebrief-org-evebrief-risk-oracle-ero-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Mcp API from EveBrief — 1 operation(s) for mcp.
  name: EveBrief MCP API
  slug: evebrief-org-mcp-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Preview API from EveBrief — 1 operation(s) for preview.
  name: EveBrief Preview API
  slug: evebrief-org-preview-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Privacy API from EveBrief — 1 operation(s) for privacy.
  name: EveBrief Privacy API
  slug: evebrief-org-privacy-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Solana API from EveBrief — 1 operation(s) for solana.
  name: EveBrief Solana API
  slug: evebrief-org-solana-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Terms API from EveBrief — 1 operation(s) for terms.
  name: EveBrief Terms API
  slug: evebrief-org-terms-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Xrpl API from EveBrief — 7 operation(s) for xrpl.
  name: EveBrief Xrpl API
  slug: evebrief-org-xrpl-api
- baseURL: https://oracle.evebrief.org/
  baseurl_source: declared
  description: The Onchain Risk Oracle API from EveBrief, for onchain risk oracle.
  name: EveBrief Onchain Risk Oracle API
  slug: evebrief-org-onchain-risk-oracle-api
artifact_total: 25
common:
- group: design
  href: https://artifacts.apis.io/evebrief-org/rules/evebrief-org-rules.yml
  title: ''
  type: Spectral
  url: rules/evebrief-org-rules.yml
- group: design
  href: https://artifacts.apis.io/evebrief-org/json-ld/evebrief-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evebrief-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/evebrief-org/vocabulary/evebrief-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evebrief-org-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/evebrief-org/changelog/evebrief-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/evebrief-org-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://oracle.evebrief.org/terms
- group: agent
  href: https://artifacts.apis.io/evebrief-org/mcp/evebrief-org-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evebrief-org-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/evebrief-org/hosts/evebrief-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evebrief-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/evebrief-org/integrations/evebrief-org-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/evebrief-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/evebrief-org/vendors/evebrief-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evebrief-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oracle.evebrief.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oracle.evebrief.org/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://oracle.evebrief.org/changelog
- group: auth
  href: https://artifacts.apis.io/evebrief-org/security/evebrief-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evebrief-org-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/evebrief-org/mcp/evebrief-org-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/evebrief-org-hosted-mcp.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://oracle.evebrief.org/.well-known/x402
- group: other
  href: https://artifacts.apis.io/evebrief-org/overlays/evebrief-org-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evebrief-org-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/evebrief-org/agentic-access/evebrief-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evebrief-org-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/evebrief-org/security/evebrief-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evebrief-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evebrief.org/
- group: company
  title: ''
  type: Blog
  url: https://evebrief.org/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://oracle.evebrief.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://oracle.evebrief.org/redoc
- group: other
  href: https://artifacts.apis.io/evebrief-org/a2a/evebrief-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/evebrief-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/evebrief-org/well-known/evebrief-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evebrief-org-well-known.yml
- group: agent
  href: https://artifacts.apis.io/evebrief-org/llms/evebrief-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evebrief-org-llms.txt
- group: design
  href: https://artifacts.apis.io/evebrief-org/conformance/evebrief-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evebrief-org-conformance.yml
- group: design
  href: https://artifacts.apis.io/evebrief-org/conventions/evebrief-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evebrief-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/evebrief-org/errors/evebrief-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evebrief-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evebrief-org/lifecycle/evebrief-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evebrief-org-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/evebrief-org/rate-limits/evebrief-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evebrief-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evebrief-org/plans/evebrief-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evebrief-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evebrief-org/data-model/evebrief-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evebrief-org-data-model.yml
- group: agent
  href: https://artifacts.apis.io/evebrief-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-09-19'
description: 'openclaw / evm-lab is the operator name on an A2A agent card served from oracle.evebrief.org, a subdomain of evebrief.org. The apex site is EveBrief, a waitlist-stage market and competitor intelligence briefing product for boutique agencies and independent consultants (indicative tiers Free / $19 / $39 a month; no API of its own). The oracle subdomain runs onchain-risk-oracle: a pay-per-task agent that checks an EVM address (eth, base, bsc, arb, op, polygon) against a curated rug-pull feed (114,110 records at probe time) and returns a none / low / high / critical risk verdict with labels, reasons and evidence. It is published as an A2A 0.3.0 JSON-RPC agent at https://oracle.evebrief.org/ (agent card at /.well-known/agent-card.json and the legacy /.well-known/agent.json), gated by x402 v2 payment of 0.01 RLUSD on the XRP Ledger mainnet through the t54 facilitator, and described by a FastAPI-generated OpenAPI 3.1.0 at /openapi.json with Swagger UI at /docs and ReDoc at /redoc.
  The card''s provider.url credits the OpenClaw open-source agent framework (github.com/openclaw/openclaw); that organization is the software the agent runs on, not this operator.'
image: https://evebrief.org/og.png
jsonld:
- class_count: 2
  name: Evebrief Org Context
  property_count: 4
  slug: evebrief-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at oracle.evebrief.org.
  name: EveBrief MCP Server
  slug: evebrief-org-hosted-mcp-yml
modified: '2026-09-19'
name: EveBrief
nav: Providers
network: true
overview: 'EveBrief publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including openclaw / evm-lab Healthz API, openclaw / evm-lab .well Known API, Base API, and 11 more. Tagged areas include Agents, A2A, x402, XRPL, and Blockchain.


  The EveBrief catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EveBrief''s developer surface includes changelog, pricing, engineering blog, documentation, API reference, and 28 more developer resources.'
plans:
- name: EveBrief Plans Pricing
  plan_count: 1
  slug: evebrief-org-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: EveBrief Rate Limits
  slug: evebrief-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: EveBrief API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: evebrief-org-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.02
  coverage:
    artifact_dirs: 31
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.8
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 52.4
    developer_ergonomics: 20.8
    discoverability: 81.7
    operational_transparency: 23.8
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 92.3
      derived: 0
      marker_coverage: 7.7
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evebrief-org/evebrief-org-2026-10-11T104312.png
security:
- kind: authentication
  name: EveBrief Authentication
  slug: evebrief-org-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EveBrief Domain Security
  slug: evebrief-org-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: EveBrief Vulnerability Disclosure
  slug: evebrief-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: check-an-evm-address-for-rug-pull-risk-paid-a2a-x402-on-xrpl
  slug: evebrief-org-onchain-risk-check
- name: risk-check
  slug: evebrief-org-risk-check
slug: evebrief-org
tags:
- Agents
- A2A
- x402
- XRPL
- Blockchain
- DeFi
- EVM
- Security
- Fraud Prevention
- Risk Management
- Agent-Native
- Market Intelligence
website: https://evebrief.org/
---
