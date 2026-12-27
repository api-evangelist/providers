---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ComparEdge Agentic Access
  operation_count: 10
  slug: comparedge-com-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://comparedge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Compare API from ComparEdge — 1 operation(s) for compare.
  name: ComparEdge Compare API
  slug: comparedge-com-compare-api
- baseURL: https://comparedge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Cost Guide API from ComparEdge — 1 operation(s) for cost guide.
  name: ComparEdge Cost Guide API
  slug: comparedge-com-cost-guide-api
- baseURL: https://comparedge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Coverage API from ComparEdge — 1 operation(s) for coverage.
  name: ComparEdge Coverage API
  slug: comparedge-com-coverage-api
- baseURL: https://comparedge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Discover API from ComparEdge — 1 operation(s) for discover.
  name: ComparEdge Discover API
  slug: comparedge-com-discover-api
- baseURL: https://comparedge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The History API from ComparEdge — 1 operation(s) for history.
  name: ComparEdge History API
  slug: comparedge-com-history-api
- baseURL: https://comparedge.com
  baseurl_source: declared
  description: The Mcp API from ComparEdge — 1 operation(s) for mcp.
  name: ComparEdge MCP API
  slug: comparedge-com-mcp-api
- baseURL: https://comparedge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from ComparEdge — 2 operation(s) for pricing.
  name: ComparEdge Pricing API
  slug: comparedge-com-pricing-api
- baseURL: https://comparedge.com
  baseurl_source: declared
  description: The Tco API from ComparEdge — 1 operation(s) for tco.
  name: ComparEdge Tco API
  slug: comparedge-com-tco-api
- baseURL: https://comparedge.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Usage API from ComparEdge — 1 operation(s) for usage.
  name: ComparEdge Usage API
  slug: comparedge-com-usage-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/comparedge-com/capabilities/comparedge-com-capability-edges.yml
  title: ComparEdge Business Capability Map
  type: CapabilityMap
  url: capabilities/comparedge-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/comparedge-com/agentic-access/comparedge-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comparedge-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/comparedge-com/rate-limits/comparedge-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comparedge-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/comparedge-com/plans/comparedge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comparedge-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/comparedge-com/rules/comparedge-com-rules.yml
  title: ''
  type: Spectral
  url: rules/comparedge-com-rules.yml
- group: design
  href: https://artifacts.apis.io/comparedge-com/json-ld/comparedge-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comparedge-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/comparedge-com/vocabulary/comparedge-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comparedge-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/comparedge-com/data-model/comparedge-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/comparedge-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/comparedge-com/changelog/comparedge-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/comparedge-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/comparedge-com/conventions/comparedge-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/comparedge-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://comparedge.com/security
- group: design
  href: https://artifacts.apis.io/comparedge-com/lifecycle/comparedge-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comparedge-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comparedge-com/errors/comparedge-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/comparedge-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/comparedge-com/conformance/comparedge-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comparedge-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/comparedge-com/overlays/comparedge-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/comparedge-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/comparedge-com/llms/comparedge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comparedge-com-llms.txt
- group: other
  href: https://artifacts.apis.io/comparedge-com/a2a/comparedge-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/comparedge-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/comparedge-com/mcp/comparedge-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/comparedge-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/comparedge-com/mcp/comparedge-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comparedge-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/comparedge-com/well-known/comparedge-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comparedge-com-security.txt
- group: agent
  href: https://artifacts.apis.io/comparedge-com/well-known/comparedge-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comparedge-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/comparedge-com/hosts/comparedge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comparedge-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/comparedge-com/integrations/comparedge-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comparedge-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/comparedge-com/vendors/comparedge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comparedge-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/comparedge-com/packages/comparedge-com-packages.yml
  title: ''
  type: SDKs
  url: packages/comparedge-com-packages.yml
- group: build
  href: https://artifacts.apis.io/comparedge-com/packages/comparedge-com-packages.yml
  title: ''
  type: Packages
  url: packages/comparedge-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://comparedge.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://comparedge.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://comparedge.com/changelog
- group: auth
  href: https://artifacts.apis.io/comparedge-com/security/comparedge-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/comparedge-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/comparedge-com/security/comparedge-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comparedge-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comparedge-com/security/comparedge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comparedge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comparedge.com/
- group: docs
  title: ''
  type: APIReference
  url: https://comparedge.com/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://comparedge.com/mcp/docs
- group: company
  title: ''
  type: Blog
  url: https://comparedge.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/comparedge
- group: operate
  title: ''
  type: Support
  url: https://comparedge.com/contact
- group: company
  title: ''
  type: About
  url: https://comparedge.com/about
- group: other
  title: ''
  type: Leadership
  url: https://comparedge.com/team
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comparedge.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comparedge.com/privacy
- group: commercial
  href: https://artifacts.apis.io/comparedge-com/terms/comparedge-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comparedge-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comparedge-com/privacy/comparedge-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comparedge-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comparedge-com/eligibility/comparedge-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comparedge-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comparedge-com/ai-preferences/comparedge-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comparedge-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comparedge-com/data-license/comparedge-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comparedge-com-data-license.yml
created: '2026-11-04'
description: ComparEdge is an independent, open-data engine for B2B SaaS and AI software procurement, publishing verified pricing, aggregated independent ratings, hidden-cost analysis and ranked alternatives for 490+ products across 44 categories. It offers a free Verified Software Pricing API (non-commercial use, attribution required) documented at comparedge.com/api-docs, an HTTP MCP server at comparedge.com/api/mcp, and a stdio MCP server published to npm as @comparedge/mcp-server, plus free tools such as an LLM API pricing calculator and a Chrome extension.
image: https://github.com/comparedge.png
json_schemas:
- name: PricingRecord
  property_count: 15
  slug: comparedge-com-pricing-record
jsonld:
- class_count: 2
  name: Comparedge Com Context
  property_count: 10
  slug: comparedge-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at comparedge.com.
  name: ComparEdge MCP Server
  slug: comparedge-mcp-server
modified: '2026-11-04'
name: ComparEdge
nav: Providers
network: true
overview: 'ComparEdge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Compare API, Cost Guide API, Coverage API, and 6 more. Tagged areas include Company, SaaS Pricing, Software Comparison, AI Tools, and Open Data.


  The ComparEdge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ComparEdge''s developer surface includes changelog, pricing, API reference, documentation, engineering blog, support, and 41 more developer resources.'
plans:
- name: ComparEdge Plans Pricing
  plan_count: 2
  slug: comparedge-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: ComparEdge Rate Limits
  slug: comparedge-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: ComparEdge API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: comparedge-com-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 13.3
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.41
  coverage:
    artifact_dirs: 36
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 60.0
    developer_ergonomics: 30.2
    discoverability: 86.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ComparEdge Authentication
  slug: comparedge-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ComparEdge Domain Security
  slug: comparedge-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ComparEdge Vulnerability Disclosure
  slug: comparedge-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ComparEdge Trust Center
  slug: comparedge-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: comparedge-com
tags:
- Company
- SaaS Pricing
- Software Comparison
- AI Tools
- Open Data
- Procurement
- MCP
- Pricing Data
website: https://comparedge.com/
---
