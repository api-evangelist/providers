---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: HYBRD Agentic Access
  operation_count: 7
  slug: hybrd-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, OAuth sign-in) that lets ChatGPT, Claude, Cursor and other MCP clients read and write a HYBRD user's profile, workouts, training plans and connec
  name: HYBRD MCP Server
  slug: hybrd-mcp-server
- baseURL: https://www.hybrd.com
  baseurl_source: declared
  description: Blog posts, press links, and FAQ answers
  name: HYBRD Content API
  slug: hybrd-content-api
- baseURL: https://www.hybrd.com
  baseurl_source: declared
  description: Site identity and indexable pages
  name: HYBRD Discovery API
  slug: hybrd-discovery-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/hybrd/agentic-access/hybrd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hybrd-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hybrd/plans/hybrd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hybrd-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hybrd/rules/hybrd-rules.yml
  title: ''
  type: Spectral
  url: rules/hybrd-rules.yml
- group: design
  href: https://artifacts.apis.io/hybrd/json-ld/hybrd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hybrd-context.jsonld
- group: design
  href: https://artifacts.apis.io/hybrd/vocabulary/hybrd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hybrd-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hybrd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hybrd/data-model/hybrd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hybrd-data-model.yml
- group: design
  href: https://artifacts.apis.io/hybrd/conventions/hybrd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hybrd-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hybrd/security/hybrd-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hybrd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hybrd/authentication/hybrd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hybrd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hybrd/scopes/hybrd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hybrd-scopes.yml
- group: design
  href: https://artifacts.apis.io/hybrd/lifecycle/hybrd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hybrd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hybrd/errors/hybrd-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hybrd-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hybrd/errors/hybrd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hybrd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hybrd/conformance/hybrd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hybrd-conformance.yml
- group: other
  href: https://artifacts.apis.io/hybrd/overlays/hybrd-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hybrd-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hybrd/llms/hybrd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hybrd-llms.txt
- group: build
  href: https://artifacts.apis.io/hybrd/mcp/hybrd-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hybrd-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hybrd/mcp/hybrd-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hybrd-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hybrd/well-known/hybrd-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hybrd-security.txt
- group: auth
  href: https://artifacts.apis.io/hybrd/well-known/hybrd-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hybrd-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hybrd/well-known/hybrd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hybrd-well-known.yml
- group: other
  href: https://artifacts.apis.io/hybrd/hosts/hybrd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hybrd-hosts.yml
- group: build
  href: https://artifacts.apis.io/hybrd/integrations/hybrd-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hybrd-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hybrd/vendors/hybrd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hybrd-vendors.yml
- group: build
  href: https://artifacts.apis.io/hybrd/packages/hybrd-packages.yml
  title: ''
  type: SDKs
  url: packages/hybrd-packages.yml
- group: build
  href: https://artifacts.apis.io/hybrd/packages/hybrd-packages.yml
  title: ''
  type: Packages
  url: packages/hybrd-packages.yml
- group: auth
  href: https://artifacts.apis.io/hybrd/security/hybrd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hybrd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hybrd/security/hybrd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hybrd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hybrd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hybrd.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.hybrd.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.hybrd.com/support
- group: start
  title: ''
  type: Login
  url: https://app.hybrd.com/
- group: other
  title: ''
  type: Leadership
  url: https://www.hybrd.com/team
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hybrd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hybrd.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.hybrd.com/llms.txt
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/hybrd-get-faster-stronger/id6670271875
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hybrd-app
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/hybrd_app
created: '2026-12-16'
description: HYBRD is a Y Combinator-backed AI coaching platform for hybrid athletes who combine strength and endurance training. Its iPhone app and "Brain" coach build and adapt training plans around a person's schedule, goals, recovery, travel and injuries, and send structured workouts to the phone or watch. HYBRD also runs a remote MCP server (streamable HTTP with OAuth sign-in) so ChatGPT, Claude, Cursor and other assistants can read a user's training history, plans and connected wearables and turn recommendations into scheduled workouts.
image: https://www.hybrd.com/assets/favicon.png
json_schemas:
- name: BlogPost
  property_count: 8
  slug: hybrd-blog-post
- name: PageList
  property_count: 1
  slug: hybrd-page-list
- name: PostList
  property_count: 1
  slug: hybrd-post-list
- name: Press
  property_count: 3
  slug: hybrd-press
- name: Product
  property_count: 13
  slug: hybrd-product
- name: SiteIdentity
  property_count: 7
  slug: hybrd-site-identity
jsonld:
- class_count: 13
  name: Hybrd Context
  property_count: 47
  slug: hybrd-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hybrd.com requiring OAuth; 19 tools listed.
  name: HYBRD MCP Server
  slug: hybrd
modified: '2026-12-16'
name: HYBRD
nav: Providers
network: true
overview: 'HYBRD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Content API, Discovery API, and 1 more. Tagged areas include Company, Fitness, AI Coaching, Training Plans, and Wearables.


  The HYBRD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HYBRD''s developer surface includes authentication, documentation, engineering blog, support, and 37 more developer resources.'
plans:
- name: HYBRD Plans Pricing
  plan_count: 10
  slug: hybrd-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: HYBRD Rate Limits
  slug: hybrd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: HYBRD API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: hybrd-rules
scopes:
- name: HYBRD Scopes
  scope_count: 8
  slug: hybrd-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 12.1
      score: 34.0
      weight: 0.15
    base: 50.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.12
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.2
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 36.6
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: HYBRD Authentication
  slug: hybrd-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: HYBRD Domain Security
  slug: hybrd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HYBRD Vulnerability Disclosure
  slug: hybrd-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: hybrd-answer-product-questions
  slug: hybrd-answer-product-questions
  url: https://artifacts.apis.io/hybrd/skills/hybrd-answer-product-questions.md
- name: hybrd-read-blog-content
  slug: hybrd-read-blog-content
  url: https://artifacts.apis.io/hybrd/skills/hybrd-read-blog-content.md
slug: hybrd
tags:
- Company
- Fitness
- AI Coaching
- Training Plans
- Wearables
- MCP
- Health
- Consumer
website: https://www.hybrd.com/
---
