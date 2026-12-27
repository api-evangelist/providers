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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.productbridge.io
  baseurl_source: declared
  description: 'Public REST API for reading and modifying ProductBridge feedback, roadmap boards, comments, votes, tags, categories, statuses, labels, users, changelog entries and help-center collections, categories '
  name: ProductBridge API
  slug: productbridge-io-api
- description: Hosted remote MCP server (Streamable HTTP) that lets Claude and other MCP clients search and read feedback, find semantically similar feedback, create and update feedback posts, roadmap items and chan
  name: ProductBridge MCP Server
  slug: productbridge-io-mcp-server
artifact_total: 21
asyncapis:
- description: ''
  name: Productbridge Io Webhooks
  slug: productbridge-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/productbridge-io/asyncapi/productbridge-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/productbridge-io-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/productbridge-io/plans/productbridge-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/productbridge-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/productbridge-io/rules/productbridge-io-rules.yml
  title: ''
  type: Spectral
  url: rules/productbridge-io-rules.yml
- group: design
  href: https://artifacts.apis.io/productbridge-io/json-ld/productbridge-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/productbridge-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/productbridge-io/vocabulary/productbridge-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/productbridge-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/productbridge-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/productbridge-io/data-model/productbridge-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/productbridge-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/productbridge-io/components/productbridge-io-components.yml
  title: ''
  type: Components
  url: components/productbridge-io-components.yml
- group: operate
  href: https://artifacts.apis.io/productbridge-io/changelog/productbridge-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/productbridge-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/productbridge-io/conventions/productbridge-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/productbridge-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/productbridge-io/security/productbridge-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/productbridge-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/productbridge-io/authentication/productbridge-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/productbridge-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/productbridge-io/scopes/productbridge-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/productbridge-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/productbridge-io/lifecycle/productbridge-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/productbridge-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/productbridge-io/errors/productbridge-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/productbridge-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/productbridge-io/conformance/productbridge-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/productbridge-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/productbridge-io/llms/productbridge-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/productbridge-io-llms.txt
- group: build
  href: https://artifacts.apis.io/productbridge-io/mcp/productbridge-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/productbridge-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/productbridge-io/mcp/productbridge-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/productbridge-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/productbridge-io/well-known/productbridge-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/productbridge-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/productbridge-io/hosts/productbridge-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/productbridge-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/productbridge-io/integrations/productbridge-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/productbridge-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/productbridge-io/vendors/productbridge-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/productbridge-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/productbridge-io/packages/productbridge-io-packages.yml
  title: ''
  type: SDKs
  url: packages/productbridge-io-packages.yml
- group: build
  href: https://artifacts.apis.io/productbridge-io/packages/productbridge-io-packages.yml
  title: ''
  type: Packages
  url: packages/productbridge-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/productbridge-io/security/productbridge-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/productbridge-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://productbridge.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.productbridge.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.productbridge.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.productbridge.io/quickstart
- group: operate
  title: ''
  type: Support
  url: https://productbridge.io/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://productbridge.io/help-center
- group: company
  title: ''
  type: Blog
  url: https://productbridge.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://productbridge.io/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.productbridge.io/roadmap
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.productbridge.io/changelog
- group: start
  title: ''
  type: SignUp
  url: https://app.productbridge.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.productbridge.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://productbridge.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://productbridge.io/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://productbridge.io/security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/productbridge-io
- group: other
  title: ''
  type: X
  url: https://x.com/productbridgeio
- group: other
  title: ''
  type: Subprocessors
  url: https://productbridge.io/legal/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://productbridge.io/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://productbridge.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://productbridge.io/legal/privacy-policy
created: '2026-12-25'
description: ProductBridge is an AI-native customer support and feedback platform for SaaS teams that puts live chat, a shared support inbox, help center, in-product surveys (NPS, CSAT, CES), feedback boards, a public roadmap and a changelog on one customer record. It exposes a public REST API (every endpoint is a POST with an organization-scoped api_key in the JSON body) for feedback posts, comments, votes, boards, tags, users, changelog entries and help-center content, HMAC-signed outbound webhooks for post, comment, vote and support-conversation events, and a hosted remote MCP server for AI assistants.
image: https://productbridge.io/f/assets/0sTAcGkJW65IdbPmYL2KoUMhY2U.png
json_schemas:
- name: PostApiExternalV1CommentsListResponse
  property_count: 3
  slug: productbridge-io-post-api-external-v1-comments-list-response
- name: PostApiExternalV1HelpArticlesListResponse
  property_count: 3
  slug: productbridge-io-post-api-external-v1-help-articles-list-response
- name: PostApiExternalV1HelpArticlesRetrieveResponse
  property_count: 21
  slug: productbridge-io-post-api-external-v1-help-articles-retrieve-response
- name: PostApiExternalV1HelpArticlesSearchResponse
  property_count: 3
  slug: productbridge-io-post-api-external-v1-help-articles-search-response
- name: PostApiExternalV1HelpCategoriesListResponse
  property_count: 3
  slug: productbridge-io-post-api-external-v1-help-categories-list-response
- name: PostApiExternalV1HelpCollectionsListResponse
  property_count: 3
  slug: productbridge-io-post-api-external-v1-help-collections-list-response
jsonld:
- class_count: 100
  name: Productbridge Io Context
  property_count: 75
  slug: productbridge-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.productbridge.io over streamable HTTP requiring OAuth; 27 tools listed.
  name: ProductBridge MCP Server
  slug: productbridge-mcp-server
modified: '2026-12-25'
name: ProductBridge
nav: Providers
network: true
overview: 'ProductBridge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Feedback, Product Management, Customer Service, Roadmaps, and Changelog.


  The ProductBridge catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ProductBridge''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 40 more developer resources.'
plans:
- name: ProductBridge Plans Pricing
  plan_count: 4
  slug: productbridge-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: ProductBridge Rate Limits
  slug: productbridge-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: ProductBridge API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: productbridge-io-rules
scopes:
- name: ProductBridge Scopes
  scope_count: 1
  slug: productbridge-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.42
      facet: regulatory
      mean: 15.1
      score: 51.2
      weight: 0.15
    base: 47.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.78
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ProductBridge Authentication
  slug: productbridge-io-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: ProductBridge Domain Security
  slug: productbridge-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ProductBridge Vulnerability Disclosure
  slug: productbridge-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: publish-help-article
  slug: productbridge-io-publish-help-article
  url: https://artifacts.apis.io/productbridge-io/skills/productbridge-io-publish-help-article.md
- name: triage-feedback
  slug: productbridge-io-triage-feedback
  url: https://artifacts.apis.io/productbridge-io/skills/productbridge-io-triage-feedback.md
- name: vote-on-behalf-of-user
  slug: productbridge-io-vote-on-behalf-of-user
  url: https://artifacts.apis.io/productbridge-io/skills/productbridge-io-vote-on-behalf-of-user.md
slug: productbridge-io
tags:
- Customer Feedback
- Product Management
- Customer Service
- Roadmaps
- Changelog
- Surveys
- Help Center
- Webhook
- MCP
- Artificial Intelligence
website: https://productbridge.io/
---
