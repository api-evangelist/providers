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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 37.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (OAuth 2.1 resource server) exposing CloudQuell cost data as 65 tools (41 read, 24 write) covering cost pivots, savings, anomalies, budgets, commitments, tag coverage, allocat
  name: CloudQuell FinOps MCP Server
  slug: cloudquell-finops-mcp-server
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/cloudquell-com/rate-limits/cloudquell-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudquell-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudquell-com/plans/cloudquell-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudquell-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cloudquell-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/cloudquell-com/changelog/cloudquell-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudquell-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudquell-com/conventions/cloudquell-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cloudquell-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudquell-com/conventions/cloudquell-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudquell-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudquell-com/authentication/cloudquell-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudquell-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudquell-com/scopes/cloudquell-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudquell-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/cloudquell-com/lifecycle/cloudquell-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudquell-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudquell-com/errors/cloudquell-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudquell-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cloudquell-com/conformance/cloudquell-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudquell-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudquell-com/llms/cloudquell-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudquell-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudquell-com/mcp/cloudquell-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudquell-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudquell-com/well-known/cloudquell-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudquell-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudquell-com/hosts/cloudquell-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudquell-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudquell-com/integrations/cloudquell-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudquell-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudquell-com/vendors/cloudquell-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudquell-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloudquell-com/security/cloudquell-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudquell-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudquell.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudquell.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudquell.com/get-started/what-is-cloudquell/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloudquell.com/mcp/reference/tool-reference/
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloudquell.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://cloudquell.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudquell.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.cloudquell.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.cloudquell.com/login
- group: operate
  title: ''
  type: Support
  url: https://cloudquell.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudquell.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudquell.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.cloudquell.com/security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudquell
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cloudquell.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloudquell-com/terms/cloudquell-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudquell-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudquell-com/privacy/cloudquell-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudquell-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudquell-com/eligibility/cloudquell-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudquell-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudquell-com/ai-preferences/cloudquell-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudquell-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudquell-com/data-license/cloudquell-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudquell-com-data-license.yml
created: '2026-11-04'
description: CloudQuell is a self-serve cloud and AI cost management (FinOps) platform that puts AWS, Azure, Google Cloud, Anthropic, OpenAI and Snowflake spend on one ledger. It provides daily cost telemetry normalized into a single schema and currency, anomaly detection from daily cost data, cost centers, tags and allocation rules for chargeback, and ranked savings recommendations, connecting through read-only cloud roles. It publishes a FinOps MCP server for AI clients and charges a flat monthly price, free under $10K/month of cloud spend.
image: https://www.cloudquell.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cloudquell.com over streamable HTTP requiring OAuth; 65 tools listed.
  name: CloudQuell MCP
  slug: cloudquell-mcp
modified: '2026-11-04'
name: CloudQuell
nav: Providers
network: true
overview: 'CloudQuell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, FinOps, Cloud Cost Management, AI Cost Management, and Cost Allocation.


  CloudQuell''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: CloudQuell Plans Pricing
  plan_count: 4
  slug: cloudquell-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: CloudQuell Rate Limits
  slug: cloudquell-com-rate-limits
scopes:
- name: CloudQuell Scopes
  scope_count: 5
  slug: cloudquell-com-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    base: 40.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.32
  coverage:
    artifact_dirs: 26
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CloudQuell Authentication
  slug: cloudquell-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CloudQuell Domain Security
  slug: cloudquell-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: cloudquell-allocation-hygiene
  slug: cloudquell-com-allocation-hygiene
  url: https://artifacts.apis.io/cloudquell-com/skills/cloudquell-com-allocation-hygiene.md
- name: cloudquell-anomaly-triage
  slug: cloudquell-com-anomaly-triage
  url: https://artifacts.apis.io/cloudquell-com/skills/cloudquell-com-anomaly-triage.md
- name: cloudquell-budget-guardrails
  slug: cloudquell-com-budget-guardrails
  url: https://artifacts.apis.io/cloudquell-com/skills/cloudquell-com-budget-guardrails.md
- name: cloudquell-savings-actions
  slug: cloudquell-com-savings-actions
  url: https://artifacts.apis.io/cloudquell-com/skills/cloudquell-com-savings-actions.md
- name: cloudquell-spend-review
  slug: cloudquell-com-spend-review
  url: https://artifacts.apis.io/cloudquell-com/skills/cloudquell-com-spend-review.md
- name: cloudquell-weekly-briefing
  slug: cloudquell-com-weekly-briefing
  url: https://artifacts.apis.io/cloudquell-com/skills/cloudquell-com-weekly-briefing.md
slug: cloudquell-com
tags:
- Company
- FinOps
- Cloud Cost Management
- AI Cost Management
- Cost Allocation
- Anomaly Detection
- Multi-Cloud
- MCP
website: https://cloudquell.com/
---
