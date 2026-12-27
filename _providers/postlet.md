---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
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
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Postlet Agentic Access
  operation_count: 12
  slug: postlet-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.postlet.ai
  baseurl_source: declared
  description: The ad account(s) your workspace is connected to.
  name: Postlet Ad accounts API
  slug: postlet-ad-accounts-api
- baseURL: https://api.postlet.ai
  baseurl_source: declared
  description: Google calls these ad groups.
  name: Postlet Ad sets API
  slug: postlet-ad-sets-api
- baseURL: https://api.postlet.ai
  baseurl_source: declared
  description: The Ads API from Postlet, for ads.
  name: Postlet Ads API
  slug: postlet-ads-api
- baseURL: https://api.postlet.ai
  baseurl_source: declared
  description: Agents and what they found.
  name: Postlet Agents API
  slug: postlet-agents-api
- baseURL: https://api.postlet.ai
  baseurl_source: declared
  description: The Audiences API from Postlet, for audiences.
  name: Postlet Audiences API
  slug: postlet-audiences-api
- baseURL: https://api.postlet.ai
  baseurl_source: declared
  description: The Campaigns API from Postlet, for campaigns.
  name: Postlet Campaigns API
  slug: postlet-campaigns-api
- baseURL: https://api.postlet.ai
  baseurl_source: declared
  description: The Metrics API from Postlet, for metrics.
  name: Postlet Metrics API
  slug: postlet-metrics-api
- baseURL: https://api.postlet.ai
  baseurl_source: declared
  description: Suggestions waiting in Postlet.
  name: Postlet Recommendations API
  slug: postlet-recommendations-api
- baseURL: https://api.postlet.ai
  baseurl_source: declared
  description: Your automation rules, read-only.
  name: Postlet Rules API
  slug: postlet-rules-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/postlet/agentic-access/postlet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postlet-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/postlet/rate-limits/postlet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postlet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postlet/plans/postlet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postlet-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postlet/rules/postlet-rules.yml
  title: ''
  type: Spectral
  url: rules/postlet-rules.yml
- group: design
  href: https://artifacts.apis.io/postlet/json-ld/postlet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postlet-context.jsonld
- group: design
  href: https://artifacts.apis.io/postlet/vocabulary/postlet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postlet-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postlet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postlet/data-model/postlet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postlet-data-model.yml
- group: design
  href: https://artifacts.apis.io/postlet/conventions/postlet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postlet-conventions.yml
- group: operate
  href: https://artifacts.apis.io/postlet/lifecycle/postlet-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/postlet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postlet/lifecycle/postlet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postlet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postlet/errors/postlet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postlet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postlet/conformance/postlet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postlet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postlet/llms/postlet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postlet-llms.txt
- group: agent
  href: https://artifacts.apis.io/postlet/mcp/postlet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postlet-mcp.yml
- group: other
  href: https://artifacts.apis.io/postlet/hosts/postlet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postlet-hosts.yml
- group: build
  href: https://artifacts.apis.io/postlet/integrations/postlet-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/postlet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/postlet/vendors/postlet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postlet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/postlet/authentication/postlet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postlet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postlet/security/postlet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postlet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postlet.ai
- group: docs
  title: ''
  type: Documentation
  url: https://postlet.ai/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://postlet.ai/api-docs/api-reference/ad-accounts
- group: start
  title: ''
  type: GettingStarted
  url: https://postlet.ai/api-docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://postlet.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://postlet.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://postlet.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postlet.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postlet.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Postlet-AI
- group: company
  title: ''
  type: Careers
  url: https://postlet.ai/careers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://postlet.ai/privacy
created: '2026-12-23'
description: 'Postlet (operated by Stratify AI, Inc., a Y Combinator-backed company) is an applied research lab building AI agents that own a marketing outcome such as qualified pipeline from paid media: they connect to LinkedIn, Meta and Google Ads, form hypotheses, run controlled experiments and holdouts, and move budget to proven winners with approval and audit trails. Postlet publishes a read-only REST API, in private beta, over the ad accounts, campaigns, ad sets, ads, performance metrics, audiences, rules, agents and recommendations it holds for a workspace.'
image: https://postlet.ai/brand/wordmark-white.png
json_schemas:
- name: AdList
  property_count: 2
  slug: postlet-ad-list
- name: AdResult
  property_count: 1
  slug: postlet-ad-result
- name: AgentList
  property_count: 2
  slug: postlet-agent-list
- name: DailyMetricList
  property_count: 3
  slug: postlet-daily-metric-list
- name: MetricsSummary
  property_count: 2
  slug: postlet-metrics-summary
- name: RuleList
  property_count: 2
  slug: postlet-rule-list
jsonld:
- class_count: 13
  name: Postlet Context
  property_count: 10
  slug: postlet-context
layout: provider
mcp_servers:
- description: Remote MCP server at postlet.ai; 2 tools listed.
  name: Postlet Docs MCP
  slug: postlet-docs-mcp
modified: '2026-12-23'
name: Postlet
nav: Providers
network: true
overview: 'Postlet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Ad accounts API, Ad sets API, Ads API, and 6 more. Tagged areas include Company, Advertising, Marketing, AI Agents, and Paid Media.


  The Postlet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Postlet''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Postlet Plans Pricing
  plan_count: 1
  slug: postlet-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Postlet Rate Limits
  slug: postlet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Postlet API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: postlet-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 52.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Postlet Authentication
  slug: postlet-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Postlet Domain Security
  slug: postlet-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: postlet
  slug: postlet-skill
  url: https://artifacts.apis.io/postlet/skills/postlet-skill.md
slug: postlet
tags:
- Company
- Advertising
- Marketing
- AI Agents
- Paid Media
- Analytics
- Experimentation
website: https://postlet.ai
---
