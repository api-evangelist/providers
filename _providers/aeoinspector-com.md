---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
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
    operation_distinctiveness: distinct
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
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AEO Inspector Agentic Access
  operation_count: 6
  slug: aeoinspector-com-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://aeoinspector.com/api/v1
  baseurl_source: declared
  description: 'Pay-per-call HTTP API for checking what AI crawlers and answer engines can read on a website: a deep AEO scan with ready-to-paste fixes, a domain security plus technical AEO report, a multi-engine AI '
  name: AEO Inspector API
  slug: aeo-inspector-api
- description: Remote Streamable HTTP MCP server at https://aeoinspector.com/mcp, no API key required, exposing a free pricing tool plus paid scan, full visibility report and domain report tools settled via x402 USD
  name: AEO Inspector MCP Server
  slug: aeo-inspector-mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/aeoinspector-com/agentic-access/aeoinspector-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aeoinspector-com-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/aeoinspector-com/integrations/aeoinspector-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aeoinspector-com-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/aeoinspector-com/rules/aeoinspector-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aeoinspector-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aeoinspector-com/conformance/aeoinspector-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aeoinspector-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/aeoinspector-com/plans/aeoinspector-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aeoinspector-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aeoinspector-com/errors/aeoinspector-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aeoinspector-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/aeoinspector-com/llms/aeoinspector-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeoinspector-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aeoinspector-com/well-known/aeoinspector-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aeoinspector-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aeoinspector-com/hosts/aeoinspector-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aeoinspector-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aeoinspector-com/vendors/aeoinspector-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aeoinspector-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aeoinspector-com/security/aeoinspector-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeoinspector-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aeoinspector.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://aeoinspector.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aeoinspector.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aeoinspector.com/privacy
- group: company
  title: ''
  type: About
  url: https://aeoinspector.com/about
- group: operate
  title: ''
  type: Contact
  url: https://aeoinspector.com/contact
- group: docs
  title: ''
  type: Guides
  url: https://aeoinspector.com/guides
- group: agent
  title: ''
  type: llms.txt
  url: https://aeoinspector.com/llms.txt
- group: agent
  title: ''
  type: MCPServerCard
  url: https://aeoinspector.com/.well-known/mcp/server-card.json
- group: commercial
  href: https://artifacts.apis.io/aeoinspector-com/terms/aeoinspector-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aeoinspector-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aeoinspector-com/privacy/aeoinspector-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aeoinspector-com-privacy-policy.yml
- group: docs
  title: ''
  type: Documentation
  url: https://aeoinspector.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aeoinspector.com/api/v1
- group: docs
  title: ''
  type: OpenAPI
  url: https://aeoinspector.com/openapi.json
- group: agent
  title: ''
  type: MCPDiscovery
  url: https://aeoinspector.com/.well-known/mcp.json
- group: agent
  title: ''
  type: MCPServerCard
  url: https://aeoinspector.com/mcp/server-card
created: '2026-10-31'
description: AEO Inspector, operated by Orion CMD LLC in Omaha, Nebraska, provides a free AI-driven AEO grading service that evaluates how well AI crawlers and agents can read, understand, and cite a website. The platform offers automated checks of robots.txt, metadata, structured data, and content without JavaScript, delivering a score out of 100 and actionable fixes. Paid reports give deeper insights across multiple AI engines. The service is accessible without signup and includes an API and MCP server for integration.
image: https://aeoinspector.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at aeoinspector.com; 4 tools listed.
  name: AEO Inspector MCP Server
  slug: aeo-inspector-mcp-server
modified: '2026-12-18'
name: AEO Inspector
nav: Providers
network: true
overview: 'AEO Inspector publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include AI crawler optimization, Answer Engine Optimization, SEO, Agent‑Ready Checks, and Structured Data.


  The AEO Inspector catalog on APIs.io includes 1 Spectral governance ruleset.


  AEO Inspector''s developer surface includes pricing, documentation, API reference, and 24 more developer resources.'
plans:
- name: AEO Inspector Plans Pricing
  plan_count: 5
  slug: aeoinspector-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: AEO Inspector Rate Limits
  slug: aeoinspector-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: AEO Inspector API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: aeoinspector-com-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.44
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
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
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aeoinspector-com/aeoinspector-com-2026-12-08T091325.png
security:
- kind: domain-security
  name: AEO Inspector Domain Security
  slug: aeoinspector-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aeoinspector-com
tags:
- AI crawler optimization
- Answer Engine Optimization
- SEO
- Agent‑Ready Checks
- Structured Data
website: https://aeoinspector.com/
---
