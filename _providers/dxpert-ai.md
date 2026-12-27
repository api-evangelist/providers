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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: dxpert.ai Agentic Access
  operation_count: 41
  slug: dxpert-ai-agentic-access
  summary_line: 41 operations · 27 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Account API from dxpert.ai, for account.
  name: dxpert.ai Account API
  slug: dxpert-ai-account-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Agents API from dxpert.ai, for agents.
  name: dxpert.ai Agents API
  slug: dxpert-ai-agents-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Architect API from dxpert.ai, for architect.
  name: dxpert.ai Architect API
  slug: dxpert-ai-architect-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Billing API from dxpert.ai, for billing.
  name: dxpert.ai Billing API
  slug: dxpert-ai-billing-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Billing Portal API from dxpert.ai, for billing portal.
  name: dxpert.ai Billing Portal API
  slug: dxpert-ai-billing-portal-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Catalog API from dxpert.ai, for catalog.
  name: dxpert.ai Catalog API
  slug: dxpert-ai-catalog-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Chat API from dxpert.ai, for chat.
  name: dxpert.ai Chat API
  slug: dxpert-ai-chat-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Checkout API from dxpert.ai, for checkout.
  name: dxpert.ai Checkout API
  slug: dxpert-ai-checkout-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Diagnostic API from dxpert.ai, for diagnostic.
  name: dxpert.ai Diagnostic API
  slug: dxpert-ai-diagnostic-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Health API from dxpert.ai, for health.
  name: dxpert.ai Health API
  slug: dxpert-ai-health-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Runtime API from dxpert.ai, for runtime.
  name: dxpert.ai Runtime API
  slug: dxpert-ai-runtime-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The System Capabilities.json API from dxpert.ai, for system capabilities.json.
  name: dxpert.ai System Capabilities.json API
  slug: dxpert-ai-system-capabilities-json-api
- baseURL: https://opwhcervi3.execute-api.ca-central-1.amazonaws.com
  baseurl_source: declared
  description: The Tools API from dxpert.ai, for tools.
  name: dxpert.ai Tools API
  slug: dxpert-ai-tools-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/dxpert-ai/agentic-access/dxpert-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dxpert-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dxpert-ai/rate-limits/dxpert-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dxpert-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dxpert-ai/plans/dxpert-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dxpert-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dxpert-ai/rules/dxpert-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/dxpert-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/dxpert-ai/json-ld/dxpert-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dxpert-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/dxpert-ai/vocabulary/dxpert-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dxpert-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dxpert-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dxpert-ai/data-model/dxpert-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dxpert-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/dxpert-ai/conventions/dxpert-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dxpert-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dxpert-ai/security/dxpert-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dxpert-ai-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/dxpert-ai/lifecycle/dxpert-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dxpert-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dxpert-ai/lifecycle/dxpert-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dxpert-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dxpert-ai/errors/dxpert-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dxpert-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dxpert-ai/errors/dxpert-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dxpert-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dxpert-ai/conformance/dxpert-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dxpert-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/dxpert-ai/overlays/dxpert-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dxpert-ai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dxpert-ai/llms/dxpert-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dxpert-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/dxpert-ai/mcp/dxpert-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dxpert-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dxpert-ai/mcp/dxpert-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dxpert-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dxpert-ai/well-known/dxpert-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dxpert-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/dxpert-ai/well-known/dxpert-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dxpert-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/dxpert-ai/hosts/dxpert-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dxpert-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/dxpert-ai/integrations/dxpert-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dxpert-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dxpert-ai/vendors/dxpert-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dxpert-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/dxpert-ai/packages/dxpert-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/dxpert-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/dxpert-ai/packages/dxpert-ai-packages.yml
  title: ''
  type: Packages
  url: packages/dxpert-ai-packages.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://dxpert.ai/store/product/roadmap
- group: auth
  href: https://artifacts.apis.io/dxpert-ai/authentication/dxpert-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dxpert-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dxpert-ai/security/dxpert-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dxpert-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dxpert-ai/security/dxpert-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dxpert-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dxpert.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://dxpert.ai/api.html
- group: commercial
  title: ''
  type: Pricing
  url: https://dxpert.ai/store/
- group: start
  title: ''
  type: Login
  url: https://dxpert.ai/store/signin
- group: operate
  title: ''
  type: Support
  url: https://dxpert.ai/support.html
- group: operate
  title: ''
  type: Contact
  url: https://dxpert.ai/contact.html
- group: auth
  title: ''
  type: TrustCenter
  url: https://dxpert.ai/trust.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dxpert.ai/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dxpert.ai/legal.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dxpert-ai
created: '2026-12-24'
description: dxpert.ai is an independent, vendor-neutral Canadian company based in Montréal that bills itself as an "AI CIO" for industrial digital transformation. It gives industrial and manufacturing operators an evidence-based verdict on whether they are ready for AI, through a free readiness diagnostic, browser-side Sparkplug B and Unified Namespace (UNS) validators, the dxpert Advisor chat agent grounded in a governed industrial-DX knowledge graph, and UNS agents (OEE Narrator, Maintenance Copilot, Root-Cause Analyst, Alarm Triage, Shift Reporter) sold in dxpert Pro. It publishes an agent-oriented JSON API with an OpenAPI description, an llms.txt index and an MCP server on GitHub.
image: https://dxpert.ai/apple-touch-icon.png
json_schemas:
- name: AccountPublicView
  property_count: 10
  slug: dxpert-ai-account-public-view
- name: AgentCapabilityManifest
  property_count: 10
  slug: dxpert-ai-agent-capability-manifest
- name: AgentSetupResponse
  property_count: 8
  slug: dxpert-ai-agent-setup-response
- name: IntakeModel
  property_count: 16
  slug: dxpert-ai-intake-model
- name: OeeNarratorRequest
  property_count: 9
  slug: dxpert-ai-oee-narrator-request
- name: RootCauseRequest
  property_count: 11
  slug: dxpert-ai-root-cause-request
jsonld:
- class_count: 77
  name: Dxpert Ai Context
  property_count: 221
  slug: dxpert-ai-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 7 tools listed.
  name: dxpert.ai MCP Server
  slug: dxpert-mcp
- description: Local (stdio) MCP server; 3 tools listed.
  name: dxpert.ai MCP Server
  slug: dxpert-uns-tools
modified: '2026-12-24'
name: dxpert.ai
nav: Providers
network: true
overview: 'dxpert.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Agents API, Architect API, and 10 more. Tagged areas include Company, Industrial AI, Industry 4.0, Manufacturing, and Unified Namespace.


  The dxpert.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  dxpert.ai''s developer surface includes authentication, API reference, pricing, support, and 36 more developer resources.'
plans:
- name: dxpert.ai Plans Pricing
  plan_count: 3
  slug: dxpert-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: dxpert.ai Rate Limits
  slug: dxpert-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: dxpert.ai API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 7
  slug: dxpert-ai-rules
score:
  band: exemplar
  composite: 68.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 62.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.28
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 82.3
    developer_ergonomics: 41.3
    discoverability: 81.7
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: dxpert.ai Authentication
  slug: dxpert-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: dxpert.ai Domain Security
  slug: dxpert-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: dxpert.ai Vulnerability Disclosure
  slug: dxpert-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: ask-advisor
  slug: dxpert-ai-ask-advisor
  url: https://artifacts.apis.io/dxpert-ai/skills/dxpert-ai-ask-advisor.md
- name: run-readiness-diagnostic
  slug: dxpert-ai-run-readiness-diagnostic
  url: https://artifacts.apis.io/dxpert-ai/skills/dxpert-ai-run-readiness-diagnostic.md
- name: run-uns-agent-from-csv
  slug: dxpert-ai-run-uns-agent-from-csv
  url: https://artifacts.apis.io/dxpert-ai/skills/dxpert-ai-run-uns-agent-from-csv.md
- name: start-a-purchase
  slug: dxpert-ai-start-a-purchase
  url: https://artifacts.apis.io/dxpert-ai/skills/dxpert-ai-start-a-purchase.md
slug: dxpert-ai
tags:
- Company
- Industrial AI
- Industry 4.0
- Manufacturing
- Unified Namespace
- Digital Transformation
- AI Agents
- MCP
website: https://dxpert.ai/
---
