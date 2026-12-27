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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AdRadar Agentic Access
  operation_count: 3
  slug: adradarmcp-cloud-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://adradarmcp.cloud
  baseurl_source: declared
  description: Meta Ad Library research, billed per call in USDC.
  name: AdRadar Ads API
  slug: adradarmcp-cloud-ads-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/adradarmcp-cloud/agentic-access/adradarmcp-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adradarmcp-cloud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adradarmcp-cloud/rules/adradarmcp-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/adradarmcp-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/adradarmcp-cloud/vocabulary/adradarmcp-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adradarmcp-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/adradarmcp-cloud/errors/adradarmcp-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adradarmcp-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adradarmcp-cloud/conformance/adradarmcp-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adradarmcp-cloud-conformance.yml
- group: build
  href: https://artifacts.apis.io/adradarmcp-cloud/integrations/adradarmcp-cloud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/adradarmcp-cloud-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adradarmcp.cloud/en/terms
- group: operate
  title: ''
  type: Support
  url: https://adradarmcp.cloud/en/support
- group: commercial
  href: https://artifacts.apis.io/adradarmcp-cloud/plans/adradarmcp-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adradarmcp-cloud-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/adradarmcp-cloud/authentication/adradarmcp-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adradarmcp-cloud-authentication.yml
- group: agent
  href: https://artifacts.apis.io/adradarmcp-cloud/llms/adradarmcp-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adradarmcp-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/adradarmcp-cloud/mcp/adradarmcp-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adradarmcp-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adradarmcp-cloud/well-known/adradarmcp-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adradarmcp-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/adradarmcp-cloud/hosts/adradarmcp-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adradarmcp-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/adradarmcp-cloud/vendors/adradarmcp-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adradarmcp-cloud-vendors.yml
- group: auth
  href: https://artifacts.apis.io/adradarmcp-cloud/security/adradarmcp-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adradarmcp-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adradarmcp.cloud/
- group: commercial
  title: ''
  type: Pricing
  url: https://adradarmcp.cloud/en/pay
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adradarmcp.cloud/privacy
- group: other
  href: https://artifacts.apis.io/adradarmcp-cloud/privacy/adradarmcp-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adradarmcp-cloud-privacy-policy.yml
created: '2026-10-31'
description: AdRadar MCP is a Meta ads radar for AI agents, connecting Claude, ChatGPT, Cursor and any MCP client to the Meta Ad Library and TikTok Creative Center. It scans competitor ads, classifies sales angles, and provides a Winning Score from 0‑100 directly within the chat. Each scan costs $0.05, with pricing shown before charge, and three free scans are offered. Creative Center Top Ads, classify sales angles, and compute a 0-100 Winning Score.
examples:
- key_count: 3
  name: AdRadar Mcp Tools
  slug: adradarmcp-cloud-mcp-tools
image: https://adradarmcp.cloud/assets/hero-bg.png
layout: provider
mcp_servers:
- description: Remote MCP server at adradarmcp.cloud.
  name: AdRadar MCP Server
  slug: adradarmcp-cloud-mcp-yml
modified: '2026-10-31'
name: AdRadar
nav: Providers
network: true
overview: 'AdRadar publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Ads API. Tagged areas include AdTech, Artificial Intelligence, Advertising, Meta, and TikTok.


  The AdRadar catalog on APIs.io includes 1 Spectral governance ruleset.


  AdRadar''s developer surface includes support, authentication, pricing, and 17 more developer resources.'
plans:
- name: AdRadar Plans Pricing
  plan_count: 6
  slug: adradarmcp-cloud-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: AdRadar API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: adradarmcp-cloud-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.57
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adradarmcp-cloud/adradarmcp-cloud-2026-12-08T091215.png
security:
- kind: authentication
  name: AdRadar Authentication
  slug: adradarmcp-cloud-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AdRadar Domain Security
  slug: adradarmcp-cloud-domain-security
  summary_line: TLSv1.3 · HSTS
slug: adradarmcp-cloud
tags:
- AdTech
- Artificial Intelligence
- Advertising
- Meta
- TikTok
website: https://adradarmcp.cloud/
---
