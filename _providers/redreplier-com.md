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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: RedReplier Agentic Access
  operation_count: 22
  slug: redreplier-com-agentic-access
  summary_line: 22 operations · 13 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ai.redreplier.com/ai-app/api/v1
  baseurl_source: declared
  description: Email digest settings
  name: RedReplier Alerts API
  slug: redreplier-com-alerts-api
- baseURL: https://ai.redreplier.com/ai-app/api/v1
  baseurl_source: declared
  description: Keyword set and its billing impact
  name: RedReplier Keywords API
  slug: redreplier-com-keywords-api
- baseURL: https://ai.redreplier.com/ai-app/api/v1
  baseurl_source: declared
  description: Matched conversations and their review state
  name: RedReplier Mentions API
  slug: redreplier-com-mentions-api
- baseURL: https://ai.redreplier.com/ai-app/api/v1
  baseurl_source: declared
  description: Sites being monitored
  name: RedReplier Websites API
  slug: redreplier-com-websites-api
- baseURL: https://ai.redreplier.com/ai-app/api/v1
  baseurl_source: declared
  description: Workspaces reachable with this key
  name: RedReplier Workspaces API
  slug: redreplier-com-workspaces-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/redreplier-com/agentic-access/redreplier-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/redreplier-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/redreplier-com/plans/redreplier-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redreplier-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/redreplier-com/rules/redreplier-com-rules.yml
  title: ''
  type: Spectral
  url: rules/redreplier-com-rules.yml
- group: design
  href: https://artifacts.apis.io/redreplier-com/json-ld/redreplier-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/redreplier-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/redreplier-com/vocabulary/redreplier-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redreplier-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/redreplier-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/redreplier-com/data-model/redreplier-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redreplier-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/redreplier-com/changelog/redreplier-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/redreplier-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/redreplier-com/errors/redreplier-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/redreplier-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/redreplier-com/conformance/redreplier-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redreplier-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redreplier-com/llms/redreplier-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redreplier-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/redreplier-com/mcp/redreplier-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/redreplier-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/redreplier-com/well-known/redreplier-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redreplier-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/redreplier-com/hosts/redreplier-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redreplier-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/redreplier-com/vendors/redreplier-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redreplier-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TarasShyn
- group: start
  title: ''
  type: GettingStarted
  url: https://redreplier.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://redreplier.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/redreplier-com/scopes/redreplier-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/redreplier-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/redreplier-com/authentication/redreplier-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redreplier-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/redreplier-com/security/redreplier-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redreplier-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redreplier.com/
- group: docs
  title: ''
  type: Documentation
  url: https://redreplier.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://redreplier.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://redreplier.com/signup
- group: other
  title: ''
  type: SignIn
  url: https://redreplier.com/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redreplier.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redreplier.com/terms
- group: company
  title: ''
  type: Blog
  url: https://redreplier.com/blog
- group: operate
  title: ''
  type: Support
  url: https://redreplier.com/support
- group: operate
  title: ''
  type: Changelog
  url: https://redreplier.com/changelog
- group: other
  title: ''
  type: MediaKit
  url: https://redreplier.com/media-kit
- group: other
  title: ''
  type: BrandFacts
  url: https://redreplier.com/brand-facts
- group: other
  title: ''
  type: Alternatives
  url: https://redreplier.com/alternatives
created: '2026-11-22'
description: RedReplier monitors Reddit and other public forums for buyer‑intent keywords, ranks matches by relevance, and alerts users so they can craft personalized replies. Plans start at $19 /month, with AI‑assisted draft replies and integrations for multiple platforms. The service aims to help founders and marketers capture sales opportunities directly from community conversations.
image: https://redreplier.com/opengraph-image.png
json_schemas:
- name: CreateWebsiteRequest
  property_count: 4
  slug: redreplier-com-create-website-request
- name: KeywordBillingPreview
  property_count: 9
  slug: redreplier-com-keyword-billing-preview
- name: Keyword
  property_count: 6
  slug: redreplier-com-keyword
- name: Mention
  property_count: 19
  slug: redreplier-com-mention
- name: UpdateWebsiteRequest
  property_count: 3
  slug: redreplier-com-update-website-request
- name: Website
  property_count: 10
  slug: redreplier-com-website
jsonld:
- class_count: 26
  name: Redreplier Com Context
  property_count: 63
  slug: redreplier-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.redreplier.com requiring an API key.
  name: RedReplier MCP Server
  slug: redreplier-com-mcp-yml
modified: '2026-11-22'
name: RedReplier
nav: Providers
network: true
overview: 'RedReplier publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alerts API, Keywords API, Mentions API, and 2 more. Tagged areas include Reddit, Lead Generation, Artificial Intelligence, Marketing, and Sales.


  The RedReplier catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RedReplier''s developer surface includes changelog, getting-started guide, API reference, authentication, documentation, pricing, signup flow, and 27 more developer resources.'
plans:
- name: RedReplier Plans Pricing
  plan_count: 3
  slug: redreplier-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: RedReplier API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 2
  slug: redreplier-com-rules
scopes:
- name: RedReplier Scopes
  scope_count: 4
  slug: redreplier-com-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.06
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 70.9
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RedReplier Authentication
  slug: redreplier-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: RedReplier Domain Security
  slug: redreplier-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: redreplier-com-manage-keywords
  slug: redreplier-com-manage-keywords
  url: https://artifacts.apis.io/redreplier-com/skills/redreplier-com-manage-keywords.md
- name: redreplier-com-mentions-workflow
  slug: redreplier-com-mentions-workflow
  url: https://artifacts.apis.io/redreplier-com/skills/redreplier-com-mentions-workflow.md
slug: redreplier-com
tags:
- Reddit
- Lead Generation
- Artificial Intelligence
- Marketing
- Sales
website: https://redreplier.com/
---
