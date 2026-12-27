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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hemut Agentic Access
  operation_count: 4
  slug: hemut-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://hemut.com
  baseurl_source: declared
  description: The Tools API from Hemut, for tools.
  name: Hemut Tools API
  slug: hemut-tools-api
artifact_total: 10
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://hemut.com/mcp
- group: agent
  href: https://artifacts.apis.io/hemut/agentic-access/hemut-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hemut-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hemut/rate-limits/hemut-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hemut-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hemut/plans/hemut-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hemut-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hemut/rules/hemut-rules.yml
  title: ''
  type: Spectral
  url: rules/hemut-rules.yml
- group: agent
  href: https://artifacts.apis.io/hemut/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hemut/conventions/hemut-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hemut-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hemut/authentication/hemut-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hemut-authentication.yml
- group: design
  href: https://artifacts.apis.io/hemut/lifecycle/hemut-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hemut-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hemut/errors/hemut-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hemut-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hemut/conformance/hemut-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hemut-conformance.yml
- group: other
  href: https://artifacts.apis.io/hemut/overlays/hemut-website-tools-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hemut-website-tools-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hemut/llms/hemut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hemut-llms.txt
- group: build
  href: https://artifacts.apis.io/hemut/mcp/hemut-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hemut-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hemut/well-known/hemut-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hemut-well-known.yml
- group: other
  href: https://artifacts.apis.io/hemut/hosts/hemut-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hemut-hosts.yml
- group: build
  href: https://artifacts.apis.io/hemut/integrations/hemut-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hemut-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hemut/vendors/hemut-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hemut-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://hemut.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.hemut.com/
- group: auth
  href: https://artifacts.apis.io/hemut/security/hemut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hemut-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://hemut.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://hemut.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://hemut.com/blog
- group: operate
  title: ''
  type: Support
  url: https://hemut.com/support
- group: start
  title: ''
  type: SignUp
  url: https://command.hemut.com/signup
- group: start
  title: ''
  type: Login
  url: https://command.hemut.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hemut.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hemut.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hemut/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Hemut_Co
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Hemut_Co
created: '2026-12-16'
description: Hemut (Hemut Co) builds an AI operating system for trucking carriers. Its flagship product, Hemut Command, runs dispatch, load tracking, invoicing and billing, PODs, IFTA fuel tax reporting, compliance and fuel in one app with the Hemi AI assistant built in; Control lets carriers run Command by chat or voice and turn SOPs into agents, and Forge automates freight RFP bidding. Hemut also offers a free owner-operator phone app, a Clean Truck Check tool, an insurance agency portal and the Climut climate initiative, and integrates with tools such as QuickBooks, Samsara, Motive, Geotab and EDI. Backed by Y Combinator. Hemut publishes a small public read-only website-tools API (OpenAPI and MCP) on hemut.com; the Command product API is not public.
image: https://hemut.com/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: Hemut MCP Server
  slug: mcp
modified: '2026-12-16'
name: Hemut
nav: Providers
network: true
overview: 'Hemut publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tools API. Tagged areas include Company, Trucking, Transportation Management System, Logistics, and Freight.


  The Hemut catalog on APIs.io includes 1 Spectral governance ruleset.


  Hemut''s developer surface includes authentication, API reference, getting-started guide, pricing, engineering blog, support, signup flow, and 25 more developer resources.'
plans:
- name: Hemut Plans Pricing
  plan_count: 5
  slug: hemut-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Hemut Rate Limits
  slug: hemut-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Hemut API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: hemut-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 46.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.1
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Hemut Authentication
  slug: hemut-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hemut Domain Security
  slug: hemut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hemut-fleet-quote
  slug: hemut-fleet-quote
  url: https://artifacts.apis.io/hemut/skills/hemut-fleet-quote.md
- name: hemut-vet-carrier
  slug: hemut-vet-carrier
  url: https://artifacts.apis.io/hemut/skills/hemut-vet-carrier.md
slug: hemut
tags:
- Company
- Trucking
- Transportation Management System
- Logistics
- Freight
- Dispatch
- Fleet Management
- Artificial Intelligence
website: https://www.hemut.com/
---
