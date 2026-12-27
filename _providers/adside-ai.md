---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.adside.ai
  baseurl_source: declared
  description: Unified API for managing ad campaigns across Meta, LinkedIn, and Google.
  name: Multi-Source Ads API
  slug: multi-source-ads-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/adside-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/adside-ai/finops/adside-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/adside-ai-finops.yml
- group: build
  href: https://artifacts.apis.io/adside-ai/integrations/adside-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/adside-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/adside-ai/rate-limits/adside-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adside-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adside-ai/plans/adside-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adside-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/adside-ai/authentication/adside-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adside-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/adside-ai/errors/adside-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adside-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adside-ai/conformance/adside-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adside-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adside-ai/llms/adside-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adside-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/adside-ai/a2a/adside-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adside-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/adside-ai/mcp/adside-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/adside-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/adside-ai/mcp/adside-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adside-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/adside-ai/well-known/adside-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adside-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/adside-ai/well-known/adside-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adside-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/adside-ai/hosts/adside-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adside-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/adside-ai/vendors/adside-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adside-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.adside.ai/en/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.adside.ai/changelog
- group: auth
  href: https://artifacts.apis.io/adside-ai/security/adside-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adside-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adside.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adside.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.adside.ai/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.adside.ai/getting-started.md
- group: company
  title: ''
  type: Blog
  url: https://www.adside.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adside.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adside.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adside.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.adside.ai/sign-up
- group: other
  title: ''
  type: SignIn
  url: https://app.adside.ai/sign-in
- group: commercial
  href: https://artifacts.apis.io/adside-ai/terms/adside-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adside-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adside-ai/privacy/adside-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adside-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adside-ai/eligibility/adside-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adside-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adside-ai/ai-preferences/adside-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adside-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adside-ai/data-license/adside-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adside-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.adside.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.adside.ai/.well-known/skills/index.json
created: '2026-10-31'
description: Adside provides a team of AI agents that manage paid advertising across Google, Meta, LinkedIn, Reddit and X (Twitter). The service offers market research, strategy drafting, creative generation, campaign monitoring, and optimization, with Claude Code and ChatGPT integration and MCP. The AI Agency plan is $990 per brand per month, or $490/month with annual prepay, and includes $100 of creative credits monthly; the managed service charges 10% of ad spend with a $2,500 monthly minimum. Users can get started via the Get Started page, access free tools, view pricing and read the blog for updates.
finops:
- has_sources: true
  method: derived
  name: Adside Finops
  primary_unit: subscription
  service_category: ''
  slug: adside-ai-finops
  template: false
image: https://www.adside.ai/assets/adside-logo-blue.svg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.adside.ai.
  name: Adside MCP Server
  slug: adside-ai-mcp-yml
modified: '2026-10-31'
name: Adside
nav: Providers
network: true
overview: 'Adside is listed with 1 API on the [APIs.io](https://apis.io/) network: Multi-Source Ads API. Tagged areas include Advertising, Artificial Intelligence, Marketing, Software-as-a-Service, and Automation.


  Adside''s developer surface includes authentication, support, changelog, documentation, API reference, getting-started guide, engineering blog, and 29 more developer resources.'
plans:
- name: Adside Plans Pricing
  plan_count: 3
  slug: adside-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Adside Rate Limits
  slug: adside-ai-rate-limits
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 51.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.5
  coverage:
    artifact_dirs: 40
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 4.5
    contract_quality: 38.4
    developer_ergonomics: 52.8
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/adside-ai/adside-ai-2026-12-08T091236.png
security:
- kind: authentication
  name: Adside Authentication
  slug: adside-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Adside Domain Security
  slug: adside-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adside-ai
tags:
- Advertising
- Artificial Intelligence
- Marketing
- Software-as-a-Service
- Automation
website: https://adside.ai/
---
