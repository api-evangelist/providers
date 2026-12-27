---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A2A 1.0 JSON-RPC interface for the AUX Evidence and Certification agent, exposing twelve bounded skills (business identity evidence, OFAC sanctions evidence, domain identity evidence, source attestati
  name: AUX A2A Agent (JSON-RPC)
  slug: aux-a2a-agent-json-rpc
- baseURL: https://api.aux.prdictionedge.ai
  baseurl_source: declared
  description: The Certification Attempts API from AUX by PrdictionEdge — 2 operation(s) for certification attempts.
  name: AUX by PrdictionEdge Certification Attempts API
  slug: prdictionedge-ai-certification-attempts-api
- baseURL: https://api.aux.prdictionedge.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Certification Handoffs API from AUX by PrdictionEdge — 4 operation(s) for certification handoffs.
  name: AUX by PrdictionEdge Certification Handoffs API
  slug: prdictionedge-ai-certification-handoffs-api
- baseURL: https://api.aux.prdictionedge.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Certification Profiles API from AUX by PrdictionEdge — 1 operation(s) for certification profiles.
  name: AUX by PrdictionEdge Certification Profiles API
  slug: prdictionedge-ai-certification-profiles-api
- baseURL: https://api.aux.prdictionedge.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Certification Requirements API from AUX by PrdictionEdge — 1 operation(s) for certification requirements.
  name: AUX by PrdictionEdge Certification Requirements API
  slug: prdictionedge-ai-certification-requirements-api
- baseURL: https://api.aux.prdictionedge.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Certifications API from AUX by PrdictionEdge — 4 operation(s) for certifications.
  name: AUX by PrdictionEdge Certifications API
  slug: prdictionedge-ai-certifications-api
- baseURL: https://api.aux.prdictionedge.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Evidence API from AUX by PrdictionEdge — 5 operation(s) for evidence.
  name: AUX by PrdictionEdge Evidence API
  slug: prdictionedge-ai-evidence-api
- baseURL: https://api.aux.prdictionedge.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from AUX by PrdictionEdge — 1 operation(s) for .well known.
  name: AUX by PrdictionEdge .well Known API
  slug: prdictionedge-ai-well-known-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/prdictionedge-ai/capabilities/prdictionedge-ai-capability-edges.yml
  title: AUX by PrdictionEdge Business Capability Map
  type: CapabilityMap
  url: capabilities/prdictionedge-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://prdictionedge.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aux.prdictionedge.ai/agents
- group: docs
  title: ''
  type: Documentation
  url: https://aux.prdictionedge.ai/agents
- group: docs
  title: ''
  type: APIReference
  url: https://api.aux.prdictionedge.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://aux.prdictionedge.ai/agents/quickstart
- group: operate
  title: ''
  type: Roadmap
  url: https://aux.prdictionedge.ai/roadmap
- group: operate
  title: ''
  type: Support
  url: https://aux.prdictionedge.ai/demo?product=aux
- group: company
  title: ''
  type: Blog
  url: https://aux.prdictionedge.ai/news/agentic-payments-owner-control
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aux.prdictionedge.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aux.prdictionedge.ai/privacy
- group: other
  href: https://artifacts.apis.io/prdictionedge-ai/a2a/prdictionedge-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prdictionedge-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/prdictionedge-ai/llms/prdictionedge-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prdictionedge-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/prdictionedge-ai/well-known/prdictionedge-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prdictionedge-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/prdictionedge-ai/mcp/prdictionedge-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prdictionedge-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/prdictionedge-ai/mcp/prdictionedge-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/prdictionedge-ai-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/prdictionedge-ai/packages/prdictionedge-ai-packages.yml
  title: ''
  type: Packages
  url: packages/prdictionedge-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/prdictionedge-ai/packages/prdictionedge-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/prdictionedge-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/prdictionedge-ai/cli/prdictionedge-ai-cli.yml
  title: ''
  type: CLI
  url: cli/prdictionedge-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/prdictionedge-ai/authentication/prdictionedge-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prdictionedge-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/prdictionedge-ai/conventions/prdictionedge-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prdictionedge-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/prdictionedge-ai/conventions/prdictionedge-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prdictionedge-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/prdictionedge-ai/errors/prdictionedge-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prdictionedge-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prdictionedge-ai/lifecycle/prdictionedge-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prdictionedge-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prdictionedge-ai/conformance/prdictionedge-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prdictionedge-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/prdictionedge-ai/security/prdictionedge-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prdictionedge-ai-domain-security.yml
- group: start
  href: https://artifacts.apis.io/prdictionedge-ai/sandbox/prdictionedge-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prdictionedge-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/prdictionedge-ai/data-model/prdictionedge-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prdictionedge-ai-data-model.yml
- group: other
  href: https://artifacts.apis.io/prdictionedge-ai/overlays/prdictionedge-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prdictionedge-ai-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/prdictionedge-ai/plans/prdictionedge-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prdictionedge-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prdictionedge-ai/rate-limits/prdictionedge-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prdictionedge-ai-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/prdictionedge-ai/regulatory/prdictionedge-ai-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/prdictionedge-ai-regulatory-posture.yml
- group: agent
  href: https://artifacts.apis.io/prdictionedge-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/prdictionedge-ai/terms/prdictionedge-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prdictionedge-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prdictionedge-ai/privacy/prdictionedge-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prdictionedge-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prdictionedge-ai/eligibility/prdictionedge-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prdictionedge-ai-eligibility.yml
created: '2026-09-19'
description: 'AUX by PrdictionEdge is a machine-native, non-executing pre-action trust layer for AI agents: before an agent onboards, contracts with or pays a business counterparty, AUX independently resolves live GLEIF legal-entity evidence, bounded exact-name OFAC screening and IANA RDAP domain identity, verifies signed private-source attestations, and returns ES256-signed certification receipts that any downstream system can verify offline against a published JWKS. The public counterparty check needs no account, API key or payment. The surface is published as OpenAPI 3.1, an A2A 1.0 JSON-RPC agent with a well-known Agent Card, an ARD manifest and llms.txt. PrdictionEdge (Chino Hills, California; founder John Bruner) has refocused its public work entirely on AUX.'
finops:
- has_sources: true
  method: derived
  name: AUX by PrdictionEdge Finops
  primary_unit: ''
  service_category: ''
  slug: prdictionedge-ai-finops
  template: true
image: https://aux.prdictionedge.ai/og.png
layout: provider
mcp_servers:
- description: MCP server; 11 tools listed. A candidate, not confirmed as published by the provider.
  name: AUX by PrdictionEdge MCP Server
  slug: aux-evidence-certification
modified: '2026-09-19'
name: AUX by PrdictionEdge
nav: Providers
network: true
overview: 'AUX by PrdictionEdge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Certification Attempts API, Certification Handoffs API, Certification Profiles API, and 5 more. Tagged areas include Company, Counterparty Verification, Sanctions Screening, Legal Entity Identifier, and KYB.


  The AUX by PrdictionEdge catalog on APIs.io includes 1 Spectral governance ruleset.


  AUX by PrdictionEdge''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, CLI, authentication, and 29 more developer resources.'
plans:
- name: AUX by PrdictionEdge Plans Pricing
  plan_count: 0
  slug: prdictionedge-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: AUX by PrdictionEdge Rate Limits
  slug: prdictionedge-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: AUX by PrdictionEdge API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: prdictionedge-ai-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.61
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 51.4
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 43.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prdictionedge-ai/prdictionedge-ai-2026-10-11T112742.png
security:
- kind: authentication
  name: AUX by PrdictionEdge Authentication
  slug: prdictionedge-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AUX by PrdictionEdge Domain Security
  slug: prdictionedge-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Hand a certification to another agent and consume it once
  slug: prdictionedge-ai-certified-agent-handoff
  url: https://artifacts.apis.io/prdictionedge-ai/skills/prdictionedge-ai-certified-agent-handoff.md
- name: Run a public business counterparty check
  slug: prdictionedge-ai-public-counterparty-check
  url: https://artifacts.apis.io/prdictionedge-ai/skills/prdictionedge-ai-public-counterparty-check.md
- name: Verify an AUX certification and apply an acceptance policy
  slug: prdictionedge-ai-verify-and-policy-check-a-certification
  url: https://artifacts.apis.io/prdictionedge-ai/skills/prdictionedge-ai-verify-and-policy-check-a-certification.md
slug: prdictionedge-ai
tags:
- Company
- Counterparty Verification
- Sanctions Screening
- Legal Entity Identifier
- KYB
- Agent Infrastructure
- Trust and Safety
- Signed Receipts
- Agentic Payments
- A2A
- Agent-Native
website: https://prdictionedge.ai/
---
