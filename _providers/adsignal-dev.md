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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: AdSignal Agentic Access
  operation_count: 6
  slug: adsignal-dev-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- baseURL: https://adsignal.dev
  baseurl_source: declared
  description: The Tools API from AdSignal, for tools.
  name: AdSignal Tools API
  slug: adsignal-dev-tools-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/adsignal-dev/agentic-access/adsignal-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adsignal-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/adsignal-dev/plans/adsignal-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adsignal-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adsignal-dev/rules/adsignal-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/adsignal-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/adsignal-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adsignal-dev/conventions/adsignal-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adsignal-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/adsignal-dev/conventions/adsignal-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adsignal-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/adsignal-dev/errors/adsignal-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adsignal-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adsignal-dev/conformance/adsignal-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adsignal-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adsignal-dev/llms/adsignal-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adsignal-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/adsignal-dev/a2a/adsignal-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adsignal-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/adsignal-dev/mcp/adsignal-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/adsignal-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/adsignal-dev/mcp/adsignal-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adsignal-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adsignal-dev/well-known/adsignal-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adsignal-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/adsignal-dev/hosts/adsignal-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/adsignal-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/adsignal-dev/integrations/adsignal-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/adsignal-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/adsignal-dev/vendors/adsignal-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/adsignal-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/adsignal-dev/packages/adsignal-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/adsignal-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/adsignal-dev/packages/adsignal-dev-packages.yml
  title: ''
  type: Packages
  url: packages/adsignal-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/adsignal-dev/authentication/adsignal-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adsignal-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adsignal-dev/security/adsignal-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adsignal-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adsignal.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://adsignal.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://adsignal.dev/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://adsignal.dev/templates
- group: start
  title: ''
  type: SignUp
  url: https://adsignal.dev/app
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/anthonymorey/adsignal-mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://adsignal.dev/ai-info
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adsignal.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adsignal.dev/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://adsignal.dev/privacy
created: '2026-12-23'
description: AdSignal (adsignal.dev, operated by Aussie-AI Ltd, England & Wales) finds local and online businesses actively paying for Facebook, Google and TikTok ads, checks their websites and Google Maps rankings across a neighbourhood grid, and returns live-verified owner emails or US mobile numbers with zero credits charged on misses. It is offered as a browser web app, a REST API described by OpenAPI 3.1, a Streamable HTTP MCP server and an A2A agent card, billed through prepaid non-expiring credit packs or accountless x402 USDC payments on Base.
image: https://adsignal.dev/static/media/adsignal-hero-poster.jpg?v=25
layout: provider
mcp_servers:
- description: Remote MCP server at adsignal.dev over streamable HTTP requiring an API key; 6 tools listed.
  name: AdSignal MCP Server
  slug: adsignal-mcp
modified: '2026-12-23'
name: AdSignal
nav: Providers
network: true
overview: 'AdSignal publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tools API. Tagged areas include Ad Intelligence, Lead Generation, B2B Sales, Contact Verification, and Local SEO.


  The AdSignal catalog on APIs.io includes 1 Spectral governance ruleset.


  AdSignal''s developer surface includes authentication, documentation, getting-started guide, signup flow, pricing, and 25 more developer resources.'
plans:
- name: AdSignal Plans Pricing
  plan_count: 3
  slug: adsignal-dev-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: AdSignal Rate Limits
  slug: adsignal-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: AdSignal API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: adsignal-dev-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.98
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AdSignal Authentication
  slug: adsignal-dev-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: AdSignal Domain Security
  slug: adsignal-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: audit-local-rank-grid
  slug: adsignal-dev-audit-local-rank-grid
  url: https://artifacts.apis.io/adsignal-dev/skills/adsignal-dev-audit-local-rank-grid.md
- name: find-ad-active-leads
  slug: adsignal-dev-find-ad-active-leads
  url: https://artifacts.apis.io/adsignal-dev/skills/adsignal-dev-find-ad-active-leads.md
- name: adsignal
  slug: adsignal-dev-skill-md-provider
  url: https://artifacts.apis.io/adsignal-dev/skills/adsignal-dev-skill-md-provider.md
- name: teardown-advertiser
  slug: adsignal-dev-teardown-advertiser
  url: https://artifacts.apis.io/adsignal-dev/skills/adsignal-dev-teardown-advertiser.md
slug: adsignal-dev
tags:
- Ad Intelligence
- Lead Generation
- B2B Sales
- Contact Verification
- Local SEO
- MCP
- Marketing Tools
website: https://adsignal.dev/
---
