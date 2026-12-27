---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP server providing token risk scans, AI reports, live signals, and whale flow data.
  name: ARC AI MCP
  slug: arc-ai-mcp
- description: 'ARC AI API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: ARC AI API
  slug: arcai-io-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/arcai-io/capabilities/arcai-io-capability-edges.yml
  title: ARC AI Business Capability Map
  type: CapabilityMap
  url: capabilities/arcai-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/arcai-io/rules/arcai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/arcai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/arcai-io/json-ld/arcai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcai-io/vocabulary/arcai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcai-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arcai-io/data-model/arcai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcai-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/arcai-io/security/arcai-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/arcai-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/arcai-io/conformance/arcai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arcai-io/llms/arcai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/arcai-io/mcp/arcai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcai-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/arcai-io/well-known/arcai-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcai-io-security.txt
- group: agent
  href: https://artifacts.apis.io/arcai-io/well-known/arcai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcai-io/hosts/arcai-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/arcai-io/packages/arcai-io-packages.yml
  title: ''
  type: SDKs
  url: packages/arcai-io-packages.yml
- group: build
  href: https://artifacts.apis.io/arcai-io/packages/arcai-io-packages.yml
  title: ''
  type: Packages
  url: packages/arcai-io-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://app.arcai.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://arcai.io/status
- group: company
  title: ''
  type: Newsroom
  url: https://arcai.io/news
- group: auth
  href: https://artifacts.apis.io/arcai-io/security/arcai-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcai-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcai-io/security/arcai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcai.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arcai.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://arcai.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://arcai.io/developers
- group: company
  title: ''
  type: Blog
  url: https://arcai.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://arcai.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcai.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcai.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://arcai.io/dashboard/api
- group: commercial
  href: https://artifacts.apis.io/arcai-io/terms/arcai-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arcai-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arcai-io/privacy/arcai-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcai-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arcai-io/eligibility/arcai-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arcai-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arcai-io/ai-preferences/arcai-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arcai-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arcai-io/data-license/arcai-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arcai-io-data-license.yml
created: '2026-11-01'
description: ARC AI is an AI‑native crypto intelligence platform that provides real‑time token risk scans, automated whale tracking with on‑chain proof, and AI‑agent signals graded in public. The service offers a free public REST API and MCP server for AI agents to analyze tokens, monitor wallets, track new launches, and surface alpha signals 24/7 on Solana. It aims to deliver transparent, automated market intelligence for crypto projects.
image: https://arcai.io/logo/arcai-logo-512.png
json_schemas:
- name: PostApiAnalyzeRequest
  property_count: 3
  slug: arcai-io-post-api-analyze-request
- name: PostApiAnalyzeResponse
  property_count: 7
  slug: arcai-io-post-api-analyze-response
- name: PostApiFeedRequest
  property_count: 3
  slug: arcai-io-post-api-feed-request
jsonld:
- class_count: 3
  name: Arcai Io Context
  property_count: 10
  slug: arcai-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at arcai.io; 9 tools listed.
  name: ARC AI MCP Server
  slug: arcai-io-mcp-yml
modified: '2026-11-01'
name: ARC AI
nav: Providers
network: true
overview: 'ARC AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Cryptocurrency, Artificial Intelligence, Intelligence, and Blockchain.


  The ARC AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ARC AI''s developer surface includes support, documentation, API reference, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: ARC AI Plans Pricing
  plan_count: 0
  slug: arcai-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: ARC AI Rate Limits
  slug: arcai-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: ARC AI API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: arcai-io-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 38.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.38
  coverage:
    artifact_dirs: 38
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 25.7
    developer_ergonomics: 39.5
    discoverability: 78.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcai-io/arcai-io-2026-12-08T192734.png
security:
- kind: authentication
  name: ARC AI Authentication
  slug: arcai-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ARC AI Domain Security
  slug: arcai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ARC AI Vulnerability Disclosure
  slug: arcai-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arcai-io
tags:
- Finance
- Cryptocurrency
- Artificial Intelligence
- Intelligence
- Blockchain
website: https://arcai.io/
---
