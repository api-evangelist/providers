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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Computable Agentic Access
  operation_count: 6
  slug: getcomputable-com-agentic-access
  summary_line: 6 operations
api_count: 2
apis:
- description: Anonymous remote MCP server exposing the Computable GPU Index to AI agents, documented at docs.getcomputable.com/mcp-server with the server URL https://mcp.getcomputable.com/mcp.
  name: Computable GPU Index MCP Server
  slug: computable-gpu-index-mcp
- description: Remote MCP server for Computable's Backchannel product, used to read boards, posts and introductions from an AI agent; documented at docs.getcomputable.com/backchannel/connect with the URL https://api
  name: Backchannel MCP Server
  slug: backchannel-mcp
- baseURL: https://api.getcomputable.com
  baseurl_source: declared
  description: Observations, history, settlement and per-provider coverage.
  name: Computable Index API
  slug: getcomputable-com-index-api
- baseURL: https://api.getcomputable.com
  baseurl_source: declared
  description: Index identity, methodology versions and history policy.
  name: Computable Methodology API
  slug: getcomputable-com-methodology-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/getcomputable-com/agentic-access/getcomputable-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getcomputable-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getcomputable-com/rate-limits/getcomputable-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getcomputable-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getcomputable-com/plans/getcomputable-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getcomputable-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getcomputable-com/rules/getcomputable-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getcomputable-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getcomputable-com/json-ld/getcomputable-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getcomputable-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getcomputable-com/vocabulary/getcomputable-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getcomputable-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getcomputable-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getcomputable-com/data-model/getcomputable-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getcomputable-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/getcomputable-com/cli/getcomputable-com-cli.yml
  title: ''
  type: CLI
  url: cli/getcomputable-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/getcomputable-com/changelog/getcomputable-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getcomputable-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/getcomputable-com/conventions/getcomputable-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getcomputable-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/getcomputable-com/conventions/getcomputable-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getcomputable-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/getcomputable/gpu-index/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/getcomputable-com/security/getcomputable-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getcomputable-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getcomputable-com/authentication/getcomputable-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getcomputable-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getcomputable-com/scopes/getcomputable-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getcomputable-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/getcomputable-com/lifecycle/getcomputable-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getcomputable-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getcomputable-com/errors/getcomputable-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/getcomputable-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/getcomputable-com/errors/getcomputable-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getcomputable-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getcomputable-com/conformance/getcomputable-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcomputable-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/getcomputable-com/overlays/getcomputable-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getcomputable-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getcomputable-com/llms/getcomputable-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcomputable-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getcomputable-com/a2a/getcomputable-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getcomputable-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/getcomputable-com/mcp/getcomputable-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getcomputable-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getcomputable-com/mcp/getcomputable-com-backchannel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getcomputable-com-backchannel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getcomputable-com/well-known/getcomputable-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcomputable-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcomputable-com/hosts/getcomputable-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcomputable-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/getcomputable-com/integrations/getcomputable-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getcomputable-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getcomputable-com/vendors/getcomputable-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcomputable-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/getcomputable-com/packages/getcomputable-com-packages.yml
  title: ''
  type: SDKs
  url: packages/getcomputable-com-packages.yml
- group: build
  href: https://artifacts.apis.io/getcomputable-com/packages/getcomputable-com-packages.yml
  title: ''
  type: Packages
  url: packages/getcomputable-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/getcomputable-com/security/getcomputable-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcomputable-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getcomputable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getcomputable.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getcomputable.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getcomputable.com/api-reference/index/latest-observation
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getcomputable.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getcomputable.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getcomputable.com/tos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getcomputable
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getcomputable
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getcomputable
created: '2026-12-16'
description: 'Computable is a Y Combinator-backed company building market infrastructure for GPU compute. Its Backchannel product is an agentic matching engine for compute deals: it connects to a team''s WhatsApp, Telegram, Slack and email, tracks every quote and deal on a private board, matches buy requests against live offers across its deal network while keeping names hidden, and shares contacts only when both sides agree, with no commission. Computable also publishes the Computable GPU Index (CGI), an open-source reference price index for GPU compute in USD per GPU-hour, published every 15 minutes with public source receipts and exposed through a REST API and an anonymous MCP server, alongside a Backchannel MCP server for reading boards, posts and introductions from an AI agent.'
image: https://www.getcomputable.com/assets/computable-pfp.png
json_schemas:
- name: AboutIndexDataResponse
  property_count: 3
  slug: getcomputable-com-about-index-data-response
- name: IndexValueDataResponse
  property_count: 0
  slug: getcomputable-com-index-value-data-response
- name: LatestIndexValueDataResponse
  property_count: 0
  slug: getcomputable-com-latest-index-value-data-response
- name: PriceHistoryDataResponse
  property_count: 3
  slug: getcomputable-com-price-history-data-response
- name: SettlementDataResponse
  property_count: 3
  slug: getcomputable-com-settlement-data-response
- name: SourcesStatusDataResponse
  property_count: 3
  slug: getcomputable-com-sources-status-data-response
jsonld:
- class_count: 44
  name: Getcomputable Com Context
  property_count: 71
  slug: getcomputable-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.back.channel over streamable HTTP requiring OAuth; 43 tools listed.
  name: Backchannel
  slug: backchannel
- description: Remote MCP server at mcp.getcomputable.com over streamable HTTP; 4 tools listed.
  name: Computable GPU Index
  slug: computable-gpu-index
modified: '2026-12-16'
name: Computable
nav: Providers
network: true
overview: 'Computable publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Index API, Methodology API, and 2 more. Tagged areas include Company, GPU Compute, Price Index, Marketplace, and AI Agents.


  The Computable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Computable''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, pricing, and 35 more developer resources.'
plans:
- name: Computable Plans Pricing
  plan_count: 2
  slug: getcomputable-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Computable Rate Limits
  slug: getcomputable-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Computable API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 3
  slug: getcomputable-com-rules
scopes:
- name: Computable Scopes
  scope_count: 3
  slug: getcomputable-com-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.69
      facet: regulatory
      mean: 20.6
      score: 45.2
      weight: 0.15
    base: 57.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.77
  coverage:
    artifact_dirs: 31
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.6
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 76.3
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: first-party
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
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 45.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Computable Authentication
  slug: getcomputable-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Computable Domain Security
  slug: getcomputable-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Computable Vulnerability Disclosure
  slug: getcomputable-com-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: analyze-gpu-price-history
  slug: getcomputable-com-analyze-gpu-price-history
  url: https://artifacts.apis.io/getcomputable-com/skills/getcomputable-com-analyze-gpu-price-history.md
- name: read-gpu-price-with-receipts
  slug: getcomputable-com-read-gpu-price-with-receipts
  url: https://artifacts.apis.io/getcomputable-com/skills/getcomputable-com-read-gpu-price-with-receipts.md
slug: getcomputable-com
tags:
- Company
- GPU Compute
- Price Index
- Marketplace
- AI Agents
- MCP
- Market Data
- Infrastructure
website: https://www.getcomputable.com/
---
