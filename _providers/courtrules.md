---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Deterministic court rules compliance checking for federal filings
  name: Court Rules API
  slug: court-rules-api
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/courtrules/integrations/courtrules-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/courtrules-integration-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.courtrules.app/blog/feed
- group: operate
  href: https://artifacts.apis.io/courtrules/rate-limits/courtrules-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/courtrules-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/courtrules/authentication/courtrules-authentication.yml
  title: ''
  type: Authentication
  url: authentication/courtrules-authentication.yml
- group: design
  href: https://artifacts.apis.io/courtrules/conformance/courtrules-conformance.yml
  title: ''
  type: Conformance
  url: conformance/courtrules-conformance.yml
- group: agent
  href: https://artifacts.apis.io/courtrules/llms/courtrules-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/courtrules-llms.txt
- group: other
  href: https://artifacts.apis.io/courtrules/a2a/courtrules-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/courtrules-a2a.yml
- group: agent
  href: https://artifacts.apis.io/courtrules/mcp/courtrules-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/courtrules-mcp.yml
- group: agent
  href: https://artifacts.apis.io/courtrules/well-known/courtrules-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/courtrules-well-known.yml
- group: other
  href: https://artifacts.apis.io/courtrules/hosts/courtrules-hosts.yml
  title: ''
  type: Hosts
  url: hosts/courtrules-hosts.yml
- group: other
  href: https://artifacts.apis.io/courtrules/vendors/courtrules-vendors.yml
  title: ''
  type: Vendors
  url: vendors/courtrules-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.courtrules.app/team
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.courtrules.app/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.courtrules.app/api-reference/overview
- group: auth
  href: https://artifacts.apis.io/courtrules/security/courtrules-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/courtrules-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.courtrules.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.courtrules.app/api
- group: start
  title: ''
  type: SignUp
  url: https://www.courtrules.app/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.courtrules.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.courtrules.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.courtrules.app/support
- group: company
  title: ''
  type: Blog
  url: https://www.courtrules.app/blog
- group: commercial
  href: https://artifacts.apis.io/courtrules/terms/courtrules-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/courtrules-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/courtrules/privacy/courtrules-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/courtrules-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/courtrules/eligibility/courtrules-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/courtrules-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/courtrules/ai-preferences/courtrules-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/courtrules-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/courtrules/data-license/courtrules-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/courtrules-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.courtrules.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.courtrules.app/.well-known/skills/index.json
created: '2026-10-02'
description: Court Rules provides structured legal and enforcement data from U.S. federal and state courts, including judge rules, filing deadlines, court holidays, and enforcement actions. The platform offers an API that enables developers to integrate court rule searches, compliance checks, and legal intelligence into products, supporting both free tier access and paid plans for higher volume and advanced features.
image: https://www.courtrules.app/opengraph-image?a428ae78c988eff6
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.courtrules.app.
  name: Court Rules MCP Server
  slug: courtrules-mcp-yml
modified: '2026-10-06'
name: Court Rules
nav: Providers
network: true
overview: 'Court Rules is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Data, CourtRules, Compliance, and US Law.


  Court Rules'' developer surface includes authentication, getting-started guide, API reference, documentation, signup flow, support, engineering blog, and 22 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 3
  name: Court Rules Rate Limits
  slug: courtrules-rate-limits
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 30.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.71
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 52.8
    discoverability: 68.3
    operational_transparency: 28.6
  previous_composite: 30.7
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/courtrules/courtrules-2026-10-11T103301.png
security:
- kind: authentication
  name: Court Rules Authentication
  slug: courtrules-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Court Rules Domain Security
  slug: courtrules-domain-security
  summary_line: TLSv1.3 · HSTS
slug: courtrules
tags:
- Legal Data
- CourtRules
- Compliance
- US Law
website: https://www.courtrules.app/
---
