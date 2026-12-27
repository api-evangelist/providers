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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Ariadne Nexus Inc. Agentic Access
  operation_count: 18
  slug: ariadnenexus-com-agentic-access
  summary_line: 18 operations · 11 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for CUSIP valuation, OFAC screening, TRACE debt radar, clearing fees, portfolio stress tests, policy briefs, safe-harbor certificates and SEC/broker-dealer forensics.
  name: Ariadne Nexus Sovereign Quant, Policy & Clearing MCP Server
  slug: quant-clearing-mcp
- description: Remote Streamable HTTP MCP server (com.ariadnenexus/mcp-server) for ANX-RFC-001 optical concordance, Beneish M-Score, OFAC Merkle commitment previews and paid zero-knowledge collateral provenance proo
  name: Ariadne Nexus Zero-PII Collateral Provenance & Institutional Forensics MCP Server
  slug: provenance-mcp
- baseURL: https://ariadnenexus.com
  baseurl_source: declared
  description: The Edge API from Ariadne Nexus Inc., for edge.
  name: Ariadne Nexus Inc. Edge API
  slug: ariadnenexus-com-edge-api
- baseURL: https://ariadnenexus.com
  baseurl_source: declared
  description: The Mpp API from Ariadne Nexus Inc., for mpp.
  name: Ariadne Nexus Inc. Mpp API
  slug: ariadnenexus-com-mpp-api
artifact_total: 14
common:
- group: build
  href: https://artifacts.apis.io/ariadnenexus-com/integrations/ariadnenexus-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ariadnenexus-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/ariadnenexus-com/agentic-access/ariadnenexus-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ariadnenexus-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ariadnenexus-com/rate-limits/ariadnenexus-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ariadnenexus-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ariadnenexus-com/plans/ariadnenexus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ariadnenexus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ariadnenexus-com/rules/ariadnenexus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ariadnenexus-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/ariadnenexus-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ariadnenexus-com/cli/ariadnenexus-com-cli.yml
  title: ''
  type: CLI
  url: cli/ariadnenexus-com-cli.yml
- group: design
  href: https://artifacts.apis.io/ariadnenexus-com/conventions/ariadnenexus-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ariadnenexus-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ariadnenexus-com/authentication/ariadnenexus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ariadnenexus-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ariadnenexus-com/lifecycle/ariadnenexus-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ariadnenexus-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ariadnenexus-com/errors/ariadnenexus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ariadnenexus-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ariadnenexus-com/conformance/ariadnenexus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ariadnenexus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ariadnenexus-com/llms/ariadnenexus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ariadnenexus-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ariadnenexus-com/a2a/ariadnenexus-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ariadnenexus-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/ariadnenexus-com/mcp/ariadnenexus-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ariadnenexus-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ariadnenexus-com/well-known/ariadnenexus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ariadnenexus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ariadnenexus-com/hosts/ariadnenexus-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ariadnenexus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ariadnenexus-com/vendors/ariadnenexus-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ariadnenexus-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ariadnenexus-com/packages/ariadnenexus-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ariadnenexus-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ariadnenexus-com/packages/ariadnenexus-com-packages.yml
  title: ''
  type: Packages
  url: packages/ariadnenexus-com-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://ariadnenexus.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/ariadnenexus-com/security/ariadnenexus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ariadnenexus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ariadnenexus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ariadnenexus.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://ariadnenexus.com/billing/checkout
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dotlink-ops
created: '2026-12-24'
description: 'Ariadne Nexus Inc. (Delaware C-Corporation, Dover, DE; listed in the MCP registry as the Ariadne Nexus Institutional Quantitative Engine) builds deterministic verification rails for aircraft and maritime closing desks, securities litigation counsel, art-secured lenders and specie underwriters: 31 CFR Part 501 OFAC SDN screening and safe-harbor closing certificates, SEC EDGAR XBRL Beneish M-Score forensics, CUSIP bond valuation and FINRA TRACE debt radar, and zero-PII art collateral provenance proofs. It exposes these through a REST API, two remote MCP servers and an A2A agent card, with free edge calculators and pay-per-call settlement via Stripe Machine Payments and x402.'
layout: provider
mcp_servers:
- description: Ariadne Nexus Inc. operates two remote Streamable HTTP MCP servers, documented on its MCP docs page, its llms.txt, its MCP server cards (/.well-known/mcp.json on both hosts) and the official MCP regis
  name: Ariadne Nexus MCP servers
  slug: ariadne-nexus-mcp-servers
modified: '2026-12-24'
name: Ariadne Nexus Inc.
nav: Providers
network: true
overview: 'Ariadne Nexus Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Edge API, Mpp API, and 2 more. Tagged areas include Quantitative Finance, Sanctions Screening, OFAC, SEC Forensics, and Fixed Income.


  The Ariadne Nexus Inc. catalog on APIs.io includes 1 Spectral governance ruleset.


  Ariadne Nexus Inc.''s developer surface includes CLI, authentication, API reference, documentation, pricing, and 21 more developer resources.'
plans:
- name: Ariadne Nexus Inc. Plans Pricing
  plan_count: 4
  slug: ariadnenexus-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: Ariadne Nexus Inc. Rate Limits
  slug: ariadnenexus-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Ariadne Nexus Inc. API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: ariadnenexus-com-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.97
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 45.9
    discoverability: 71.7
    operational_transparency: 33.3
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ariadne Nexus Inc. Authentication
  slug: ariadnenexus-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Ariadne Nexus Inc. Domain Security
  slug: ariadnenexus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ariadnenexus-earnings-forensics
  slug: ariadnenexus-com-earnings-forensics
  url: https://artifacts.apis.io/ariadnenexus-com/skills/ariadnenexus-com-earnings-forensics.md
- name: ariadnenexus-screen-ofac-counterparty
  slug: ariadnenexus-com-screen-ofac-counterparty
  url: https://artifacts.apis.io/ariadnenexus-com/skills/ariadnenexus-com-screen-ofac-counterparty.md
- name: ariadnenexus-value-a-bond
  slug: ariadnenexus-com-value-a-bond
  url: https://artifacts.apis.io/ariadnenexus-com/skills/ariadnenexus-com-value-a-bond.md
slug: ariadnenexus-com
tags:
- Quantitative Finance
- Sanctions Screening
- OFAC
- SEC Forensics
- Fixed Income
- Art Lending
- Securities Litigation
- MCP
- x402
- Machine Payments
website: https://ariadnenexus.com/
---
