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
  - sandbox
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CasaNest Agentic Access
  operation_count: 3
  slug: casanest-eu-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Partner API (v1) for CRM provider accounts to read the import reports of agencies that connected their CRM to CasaNest (GET /agencias, GET /corridas/:id) and manage agency pre-approvals (/agencias-pre
  name: CasaNest CRM Partner API
  slug: casanest-crm-partner-api
- baseURL: https://casanest.eu
  baseurl_source: declared
  conformant_ops: 0
  description: The Public API from CasaNest — 3 operation(s) for public.
  name: CasaNest Public API
  slug: casanest-eu-public-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/casanest-eu/capabilities/casanest-eu-capability-edges.yml
  title: CasaNest Business Capability Map
  type: CapabilityMap
  url: capabilities/casanest-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/casanest-eu/agentic-access/casanest-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/casanest-eu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/casanest-eu/rate-limits/casanest-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/casanest-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/casanest-eu/plans/casanest-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/casanest-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/casanest-eu/rules/casanest-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/casanest-eu-rules.yml
- group: agent
  href: https://artifacts.apis.io/casanest-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/casanest-eu/conventions/casanest-eu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/casanest-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/casanest-eu/conventions/casanest-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/casanest-eu-conventions.yml
- group: start
  href: https://artifacts.apis.io/casanest-eu/sandbox/casanest-eu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/casanest-eu-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/casanest-eu/authentication/casanest-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/casanest-eu-authentication.yml
- group: operate
  href: https://artifacts.apis.io/casanest-eu/lifecycle/casanest-eu-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/casanest-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/casanest-eu/lifecycle/casanest-eu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/casanest-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/casanest-eu/errors/casanest-eu-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/casanest-eu-error-codes.yml
- group: design
  href: https://artifacts.apis.io/casanest-eu/errors/casanest-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/casanest-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/casanest-eu/conformance/casanest-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/casanest-eu-conformance.yml
- group: other
  href: https://artifacts.apis.io/casanest-eu/overlays/casanest-eu-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/casanest-eu-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/casanest-eu/llms/casanest-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/casanest-eu-llms.txt
- group: build
  href: https://artifacts.apis.io/casanest-eu/mcp/casanest-eu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/casanest-eu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/casanest-eu/mcp/casanest-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/casanest-eu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/casanest-eu/well-known/casanest-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/casanest-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/casanest-eu/hosts/casanest-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/casanest-eu-hosts.yml
- group: build
  href: https://artifacts.apis.io/casanest-eu/integrations/casanest-eu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/casanest-eu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/casanest-eu/vendors/casanest-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/casanest-eu-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://casanest.eu/
- group: auth
  href: https://artifacts.apis.io/casanest-eu/security/casanest-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casanest-eu-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://casanest.eu/en/crm/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://casanest.eu/en/ai
- group: operate
  title: ''
  type: Support
  url: https://casanest.eu/en/help
- group: commercial
  title: ''
  type: Pricing
  url: https://casanest.eu/en/plans
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.casanest.eu/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://casanest.eu/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://casanest.eu/newsletter
- group: commercial
  title: ''
  type: TermsOfService
  url: https://casanest.eu/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casanest.eu/en/privacy
- group: company
  title: ''
  type: About
  url: https://casanest.eu/en/about
- group: operate
  title: ''
  type: Contact
  url: https://casanest.eu/contacto
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/casanestpt
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/casanest_pt/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@casanest_pt
- group: commercial
  href: https://artifacts.apis.io/casanest-eu/terms/casanest-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casanest-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/casanest-eu/privacy/casanest-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/casanest-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/casanest-eu/eligibility/casanest-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/casanest-eu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/casanest-eu/ai-preferences/casanest-eu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/casanest-eu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/casanest-eu/data-license/casanest-eu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/casanest-eu-data-license.yml
created: '2026-11-03'
description: CasaNest (casanest.eu) is a Portuguese real-estate portal, a BlueStreet project, for finding property to buy, rent or rent for holidays, plus property swaps and businesses for sale or leasehold transfer (trespasses) across Portugal. Private sellers and agencies list for free; agencies can import portfolios from their CRM by feed, Excel, CSV or XML, and CRM vendors integrate via documented feeds. For AI assistants it publishes a no-auth remote MCP server (https://casanest.eu/mcp), a read-only public REST API (OpenAPI 3.1) for searching listings and municipal housing statistics, an llms.txt index and a test-mode sandbox.
finops:
- has_sources: true
  method: derived
  name: CasaNest Finops
  primary_unit: subscription
  service_category: ''
  slug: casanest-eu-finops
  template: false
image: https://casanest.eu/-/opengraph-image-kqgmn0.jpg?opengraph-image.2cns_bjeqr_hx.jpg
layout: provider
mcp_servers:
- description: Official remote MCP server for the read-only CasaNest public property catalogue in Portugal (search, read and compare public listings; INE municipal housing statistics). Registered in the MCP Registry
  name: CasaNest MCP Server
  slug: casanest-mcp-server
modified: '2026-11-03'
name: CasaNest
nav: Providers
network: true
overview: 'CasaNest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Company, Real Estate, Property Listings, Portugal, and PropTech.


  The CasaNest catalog on APIs.io includes 1 Spectral governance ruleset.


  CasaNest''s developer surface includes sandbox, authentication, documentation, getting-started guide, support, pricing, engineering blog, and 37 more developer resources.'
plans:
- name: CasaNest Plans Pricing
  plan_count: 3
  slug: casanest-eu-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: CasaNest Rate Limits
  slug: casanest-eu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: CasaNest API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: casanest-eu-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 49.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.99
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 46.7
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CasaNest Authentication
  slug: casanest-eu-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CasaNest Domain Security
  slug: casanest-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: casanest-municipal-housing-statistics
  slug: casanest-eu-municipal-housing-statistics
  url: https://artifacts.apis.io/casanest-eu/skills/casanest-eu-municipal-housing-statistics.md
- name: casanest-search-and-compare-properties
  slug: casanest-eu-search-and-compare-properties
  url: https://artifacts.apis.io/casanest-eu/skills/casanest-eu-search-and-compare-properties.md
slug: casanest-eu
tags:
- Company
- Real Estate
- Property Listings
- Portugal
- PropTech
- CRM Integration
- MCP
- Housing Statistics
website: https://casanest.eu/
---
