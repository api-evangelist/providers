---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 26.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://countersignatory.com/v1
  baseurl_source: declared
  description: JSON API for the Countersignatory Spot Index, task quotes, orders and x402 payment, as documented in the provider's llms.txt.
  name: Countersignatory API
  slug: countersignatory-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/countersignatory-com/plans/countersignatory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/countersignatory-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/countersignatory-com/rules/countersignatory-com-rules.yml
  title: ''
  type: Spectral
  url: rules/countersignatory-com-rules.yml
- group: design
  href: https://artifacts.apis.io/countersignatory-com/json-ld/countersignatory-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/countersignatory-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/countersignatory-com/vocabulary/countersignatory-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/countersignatory-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/countersignatory-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/countersignatory-com/data-model/countersignatory-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/countersignatory-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/countersignatory-com/conventions/countersignatory-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/countersignatory-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/countersignatory-com/authentication/countersignatory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/countersignatory-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/countersignatory-com/lifecycle/countersignatory-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/countersignatory-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/countersignatory-com/errors/countersignatory-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/countersignatory-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/countersignatory-com/conformance/countersignatory-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/countersignatory-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/countersignatory-com/overlays/countersignatory-com-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/countersignatory-com-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/countersignatory-com/llms/countersignatory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/countersignatory-com-llms.txt
- group: build
  href: https://artifacts.apis.io/countersignatory-com/mcp/countersignatory-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/countersignatory-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/countersignatory-com/mcp/countersignatory-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/countersignatory-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/countersignatory-com/hosts/countersignatory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/countersignatory-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/countersignatory-com/integrations/countersignatory-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/countersignatory-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/countersignatory-com/vendors/countersignatory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/countersignatory-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/countersignatory-com/packages/countersignatory-com-packages.yml
  title: ''
  type: SDKs
  url: packages/countersignatory-com-packages.yml
- group: build
  href: https://artifacts.apis.io/countersignatory-com/packages/countersignatory-com-packages.yml
  title: ''
  type: Packages
  url: packages/countersignatory-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/countersignatory-com/security/countersignatory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/countersignatory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://countersignatory.com/
- group: docs
  title: ''
  type: Documentation
  url: https://countersignatory.com/llms.txt
- group: other
  title: ''
  type: Methodology
  url: https://countersignatory.com/methodology
- group: company
  title: The going rate for a human minute (launch essay)
  type: Blog
  url: https://countersignatory.com/essay
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://countersignatory.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: mailto:index@countersignatory.com
- group: other
  href: https://artifacts.apis.io/countersignatory-com/privacy/countersignatory-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/countersignatory-com-privacy-policy.yml
created: '2026-11-04'
description: 'Countersignatory (Countersignatory Ltd, registered in England and Wales, company no. 17404503, London) runs a spot index and quote engine for verified human judgment: "the going rate for a human minute". When an AI agent reaches a step it should not take alone, it posts a task with a maximum bid and a named, screened human answers within the deadline or the payment is refunded. Four tiers are offered by what the responder has at stake: Check, Consensus, Countersign and Seal (notarial acts via a licensed partner). It exposes a JSON API under /v1 (index, quotes, orders, x402 payments) and an MCP endpoint for agents.'
image: https://countersignatory.com/og.png
json_schemas:
- name: PostV1OrdersRequest
  property_count: 5
  slug: countersignatory-com-post-v1-orders-request
- name: PostV1QuotesRequest
  property_count: 3
  slug: countersignatory-com-post-v1-quotes-request
jsonld:
- class_count: 2
  name: Countersignatory Com Context
  property_count: 7
  slug: countersignatory-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at countersignatory.com over streamable HTTP; 5 tools listed.
  name: Countersignatory MCP Server
  slug: countersignatory
modified: '2026-11-04'
name: Countersignatory
nav: Providers
network: true
overview: 'Countersignatory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human-in-the-loop, AI Agents, Human Verification, and Marketplace.


  The Countersignatory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Countersignatory''s developer surface includes authentication, documentation, engineering blog, support, and 24 more developer resources.'
plans:
- name: Countersignatory Plans Pricing
  plan_count: 8
  slug: countersignatory-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Countersignatory Rate Limits
  slug: countersignatory-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Countersignatory API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: countersignatory-com-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 34.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 34.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Countersignatory Authentication
  slug: countersignatory-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Countersignatory Domain Security
  slug: countersignatory-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: buy-a-human-check
  slug: countersignatory-com-buy-a-human-check
  url: https://artifacts.apis.io/countersignatory-com/skills/countersignatory-com-buy-a-human-check.md
slug: countersignatory-com
tags:
- Company
- Human-in-the-loop
- AI Agents
- Human Verification
- Marketplace
- Pricing Index
- x402
- MCP
website: https://countersignatory.com/
---
