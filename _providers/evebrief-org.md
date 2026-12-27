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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: EveBrief Risk Oracle Agentic Access
  operation_count: 30
  slug: evebrief-org-agentic-access
  summary_line: 30 operations · 13 acting
api_count: 2
apis:
- description: 'Agent2Agent (A2A) surface of EveBrief Risk Oracle: an agent card at https://oracle.evebrief.org/.well-known/agent-card.json (provider EveBrief Risk Oracle, https://evebrief.org) advertising the on-cha'
  name: EveBrief Risk Oracle A2A Agent
  slug: onchain-risk-oracle-a2a-agent
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Healthz API from EveBrief Risk Oracle, for healthz.
  name: EveBrief Risk Oracle Healthz API
  slug: evebrief-org-healthz-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The .well Known API from EveBrief Risk Oracle, for .well known.
  name: EveBrief Risk Oracle .well Known API
  slug: evebrief-org-well-known-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Base API from EveBrief, for base.
  name: EveBrief Risk Oracle Base API
  slug: evebrief-org-base-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Changelog API from EveBrief, for changelog.
  name: EveBrief Risk Oracle Changelog API
  slug: evebrief-org-changelog-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Check API from EveBrief, for check.
  name: EveBrief Risk Oracle Check API
  slug: evebrief-org-check-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The EveBrief Risk Oracle (ERO) API from EveBrief, for evebrief risk oracle (ero).
  name: EveBrief Risk Oracle (ERO) API
  slug: evebrief-org-evebrief-risk-oracle-ero-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: Remote MCP server (Streamable HTTP, JSON-RPC) at https://oracle.evebrief.org/mcp, registered in the official MCP Registry as org.evebrief.oracle/risk-check. Exposes check_address (paid per call via x4
  name: EveBrief Risk Oracle MCP Server
  slug: evebrief-org-mcp-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Preview API from EveBrief, for preview.
  name: EveBrief Risk Oracle Preview API
  slug: evebrief-org-preview-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Privacy API from EveBrief, for privacy.
  name: EveBrief Risk Oracle Privacy API
  slug: evebrief-org-privacy-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Solana API from EveBrief, for solana.
  name: EveBrief Risk Oracle Solana API
  slug: evebrief-org-solana-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Terms API from EveBrief, for terms.
  name: EveBrief Risk Oracle Terms API
  slug: evebrief-org-terms-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Xrpl API from EveBrief, for xrpl.
  name: EveBrief Risk Oracle Xrpl API
  slug: evebrief-org-xrpl-api
- baseURL: https://oracle.evebrief.org/
  baseurl_source: declared
  description: The Onchain Risk Oracle API from EveBrief, for onchain risk oracle.
  name: EveBrief Risk Oracle Onchain Risk Oracle API
  slug: evebrief-org-onchain-risk-oracle-api
- baseURL: https://oracle.evebrief.org
  baseurl_source: declared
  description: The Stats API from EveBrief Risk Oracle, for stats.
  name: EveBrief Risk Oracle Stats API
  slug: evebrief-org-stats-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/evebrief-org/capabilities/evebrief-org-capability-edges.yml
  title: EveBrief Risk Oracle Business Capability Map
  type: CapabilityMap
  url: capabilities/evebrief-org-capability-edges.yml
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evebriefriskoracle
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
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://evebrief.org/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://oracle.evebrief.org/.well-known/agent-skills/index.json
created: '2026-09-19'
description: 'EveBrief Risk Oracle (ERO) is a pay-per-call on-chain risk check for EVM and Solana tokens and wallets, built for AI agents and served from oracle.evebrief.org. Given a token, deployer or wallet address it returns a none / low / high / critical verdict with reasons and evidence, separating findings confirmed on-chain (rug pulls with the buyers'' loss, liquidity pulls to the deployer, linked transactions) from heuristic signals such as rug-factory networks, linked wallets, possible fakes and copycats of known tokens, and, with deep=true, live contract red flags. Each check is paid per call over x402 v2: RLUSD on the XRP Ledger, USDC on Base, or USDC/USDT on Solana; an unpaid request returns HTTP 402 with the payment terms. The service publishes an OpenAPI 3.1 contract at https://oracle.evebrief.org/openapi.json, an x402 discovery document at /.well-known/x402, an A2A agent card, and a remote MCP server at https://oracle.evebrief.org/mcp listed in the official MCP Registry as
  org.evebrief.oracle/risk-check. The apex evebrief.org site is the landing page of the risk oracle.'
image: https://evebrief.org/og.png
jsonld:
- class_count: 2
  name: Evebrief Org Context
  property_count: 4
  slug: evebrief-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at oracle.evebrief.org; 3 tools listed.
  name: EveBrief Risk Oracle (ERO) MCP server
  slug: evebrief-risk-oracle-ero-mcp-server
modified: '2026-12-06'
name: EveBrief Risk Oracle
nav: Providers
network: true
overview: 'EveBrief Risk Oracle publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Healthz API, .well Known API, Base API, and 12 more. Tagged areas include Agents, A2A, x402, XRPL, and Blockchain.


  The EveBrief Risk Oracle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EveBrief Risk Oracle''s developer surface includes changelog, pricing, engineering blog, documentation, API reference, and 32 more developer resources.'
plans:
- name: EveBrief Risk Oracle Plans Pricing
  plan_count: 3
  slug: evebrief-org-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: EveBrief Risk Oracle Rate Limits
  slug: evebrief-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: EveBrief Risk Oracle API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 7
  slug: evebrief-org-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.45
  coverage:
    artifact_dirs: 33
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 52.7
    developer_ergonomics: 20.3
    discoverability: 81.7
    operational_transparency: 28.6
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 92.9
      derived: 0
      marker_coverage: 14.3
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evebrief-org/evebrief-org-2026-10-11T104312.png
security:
- kind: authentication
  name: EveBrief Risk Oracle Authentication
  slug: evebrief-org-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EveBrief Risk Oracle Domain Security
  slug: evebrief-org-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: EveBrief Risk Oracle Vulnerability Disclosure
  slug: evebrief-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: check-an-address-for-on-chain-risk-with-ero
  slug: evebrief-org-onchain-risk-check
  url: https://artifacts.apis.io/evebrief-org/skills/evebrief-org-onchain-risk-check.md
- name: risk-check
  slug: evebrief-org-risk-check
  url: https://artifacts.apis.io/evebrief-org/skills/evebrief-org-risk-check.md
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
- MCP
- Solana
- Base
website: https://evebrief.org/
---
