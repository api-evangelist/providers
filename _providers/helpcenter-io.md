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
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 1
  name: HelpCenter.io Agentic Access
  operation_count: 107
  slug: helpcenter-io-agentic-access
  summary_line: 107 operations · 65 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: The API itself, the help centers a credential can act on, its account, and a full export.
  name: HelpCenter.io Account API
  slug: helpcenter-io-account-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: Help centers an AI agent creates with no account and hands its user to claim.
  name: HelpCenter.io Agent help centers API
  slug: helpcenter-io-agent-help-centers-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: 'Answers written by AI from the help center''s articles, with their sources: built for KBAnywhere, the browser extension a support team searches its knowledge base with.'
  name: HelpCenter.io AI answers API
  slug: helpcenter-io-ai-answers-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: Daily analytics reports.
  name: HelpCenter.io Analytics API
  slug: helpcenter-io-analytics-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: 'Articles: list, read, create, update, delete, bulk import, reader feedback.'
  name: HelpCenter.io Articles API
  slug: helpcenter-io-articles-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: 'Categories: list, create, update, delete and order, and the order of their articles.'
  name: HelpCenter.io Categories API
  slug: helpcenter-io-categories-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: Groups of staged changes published together, now or on a schedule.
  name: HelpCenter.io Change sets API
  slug: helpcenter-io-change-sets-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: Reader comments on articles and their moderation.
  name: HelpCenter.io Comments API
  slug: helpcenter-io-comments-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: 'The help center''s own domain: set it, read the DNS record to add and follow its certificate until it is live, remove it.'
  name: HelpCenter.io Custom domain API
  slug: helpcenter-io-custom-domain-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: Images to embed in article content.
  name: HelpCenter.io Images API
  slug: helpcenter-io-images-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: 'Bring a knowledge base in from Zendesk, Intercom, Document360, Help Scout, Front, HelpDocs or KnowledgeBase with HelpCenter.io''s importer: scan, choose, run, follow, then map the old addresses to the '
  name: HelpCenter.io Imports API
  slug: helpcenter-io-imports-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: The team's private editorial notes on articles. Readers never see these.
  name: HelpCenter.io Notes API
  slug: helpcenter-io-notes-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: Paths the help center would otherwise not find, sent on to its pages or other addresses.
  name: HelpCenter.io Redirects API
  slug: helpcenter-io-redirects-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: Edits saved for review before they go live, published one article at a time, and its earlier versions.
  name: HelpCenter.io Staged changes API
  slug: helpcenter-io-staged-changes-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: 'Serve the help center from a path of your own website, such as `https://www.example.com/help`, through a proxy you run: save the address, read what the proxy needs, run the setup check through it, and'
  name: HelpCenter.io Subfolder hosting API
  slug: helpcenter-io-subfolder-hosting-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: 'The help center''s v2 design: draft, publish, themes and versions.'
  name: HelpCenter.io Template API
  slug: helpcenter-io-template-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: 'Interface strings: the help center''s own wording (buttons, headings), per language.'
  name: HelpCenter.io Translations API
  slug: helpcenter-io-translations-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: Signed notifications when articles or categories change.
  name: HelpCenter.io Webhooks API
  slug: helpcenter-io-webhooks-api
- baseURL: https://api.helpcenter.io
  baseurl_source: declared
  description: 'The widget''s install details and the websites allowed to embed the help center, and the embeddable FAQ sections a customer places on their own pages: create, change and delete them, and choose and ord'
  name: HelpCenter.io Widget and FAQ sections API
  slug: helpcenter-io-widget-and-faq-sections-api
artifact_total: 42
common:
- group: agent
  href: https://artifacts.apis.io/helpcenter-io/agentic-access/helpcenter-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helpcenter-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/helpcenter-io/rate-limits/helpcenter-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/helpcenter-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/helpcenter-io/plans/helpcenter-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helpcenter-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/rules/helpcenter-io-rules.yml
  title: ''
  type: Spectral
  url: rules/helpcenter-io-rules.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/json-ld/helpcenter-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helpcenter-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/helpcenter-io/vocabulary/helpcenter-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helpcenter-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/helpcenter-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/data-model/helpcenter-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helpcenter-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/components/helpcenter-io-components.yml
  title: ''
  type: Components
  url: components/helpcenter-io-components.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/conventions/helpcenter-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/helpcenter-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/conventions/helpcenter-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/helpcenter-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/lifecycle/helpcenter-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/helpcenter-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/errors/helpcenter-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/helpcenter-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/errors/helpcenter-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/helpcenter-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/helpcenter-io/conformance/helpcenter-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helpcenter-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/helpcenter-io/overlays/helpcenter-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/helpcenter-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/helpcenter-io/llms/helpcenter-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helpcenter-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/helpcenter-io/llms/helpcenter-io-developers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helpcenter-io-developers-llms.txt
- group: build
  href: https://artifacts.apis.io/helpcenter-io/mcp/helpcenter-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/helpcenter-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/helpcenter-io/well-known/helpcenter-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helpcenter-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/helpcenter-io/hosts/helpcenter-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/helpcenter-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/helpcenter-io/integrations/helpcenter-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/helpcenter-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/helpcenter-io/vendors/helpcenter-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/helpcenter-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/helpcenter-io/packages/helpcenter-io-packages.yml
  title: ''
  type: SDKs
  url: packages/helpcenter-io-packages.yml
- group: build
  href: https://artifacts.apis.io/helpcenter-io/packages/helpcenter-io-packages.yml
  title: ''
  type: Packages
  url: packages/helpcenter-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/helpcenter-io/scopes/helpcenter-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/helpcenter-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/helpcenter-io/authentication/helpcenter-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helpcenter-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://helpcenter.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.helpcenter.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.helpcenter.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.helpcenter.io/category/17844-rest-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.helpcenter.io/content/quickstart-your-first-request
- group: operate
  title: ''
  type: HelpCenter
  url: https://self.helpcenter.io/
- group: operate
  title: ''
  type: Support
  url: https://self.helpcenter.io/contacts
- group: company
  title: ''
  type: Blog
  url: https://helpcenter.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://helpcenter.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://helpcenter.io/app/signup
- group: start
  title: ''
  type: Login
  url: https://helpcenter.io/app/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helpcenter.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helpcenter.io/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/helpcenter-io/
- group: agent
  title: ''
  type: MCPServer
  url: https://helpcenter.io/integrations/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://helpcenter.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/helpcenter-io/security/helpcenter-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpcenter-io-domain-security.yml
created: '2026-12-24'
description: HelpCenter.io is knowledge base and help center software for building branded, searchable self-service documentation, combining an easy help center editor, grounded AI answers drawn from your own help articles, and an embeddable AI Widget that recommends help in context. For developers it publishes a REST API, webhooks, OAuth 2.1 and API-key authentication, a widget JavaScript API, JWT single sign-on, and an MCP server that lets AI assistants and agents create, migrate and maintain a help center (listed in the MCP registry as "HelpCenter.io for agents").
image: https://statics.helpcenter.io/images/og/home.jpg
json_schemas:
- name: AccountResponse
  property_count: 5
  slug: helpcenter-io-account-response
- name: AgentHelpCenterStatus
  property_count: 13
  slug: helpcenter-io-agent-help-center-status
- name: Article
  property_count: 27
  slug: helpcenter-io-article
- name: ArticleWriteFields
  property_count: 12
  slug: helpcenter-io-article-write-fields
- name: TemplateOperationResult
  property_count: 2
  slug: helpcenter-io-template-operation-result
- name: TemplateOutline
  property_count: 11
  slug: helpcenter-io-template-outline
jsonld:
- class_count: 120
  name: Helpcenter Io Context
  property_count: 274
  slug: helpcenter-io-context
layout: provider
mcp_servers:
- description: ''
  name: HelpCenter.io MCP Server
  slug: mcp
modified: '2026-12-24'
name: HelpCenter.io
nav: Providers
network: true
overview: 'HelpCenter.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Agent help centers API, AI answers API, and 16 more. Tagged areas include Company, Knowledge Base, Help Center, Customer Service, and Documentation.


  The HelpCenter.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HelpCenter.io''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: HelpCenter.io Plans Pricing
  plan_count: 3
  slug: helpcenter-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 22
  name: HelpCenter.io Rate Limits
  slug: helpcenter-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: HelpCenter.io API Rules
  rule_count: 73
  severity_counts:
    error: 58
    hint: 0
    info: 6
    warn: 9
  slug: helpcenter-io-rules
scopes:
- name: HelpCenter.io Scopes
  scope_count: 16
  slug: helpcenter-io-scopes
  summary_line: 16 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 61.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.85
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.1
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: HelpCenter.io Authentication
  slug: helpcenter-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: HelpCenter.io Domain Security
  slug: helpcenter-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: helpcenter-io-close-content-gaps
  slug: helpcenter-io-close-content-gaps
  url: https://artifacts.apis.io/helpcenter-io/skills/helpcenter-io-close-content-gaps.md
- name: helpcenter-io-create-and-reorder-categories
  slug: helpcenter-io-create-and-reorder-categories
  url: https://artifacts.apis.io/helpcenter-io/skills/helpcenter-io-create-and-reorder-categories.md
- name: helpcenter-io-create-help-center-for-new-user
  slug: helpcenter-io-create-help-center-for-new-user
  url: https://artifacts.apis.io/helpcenter-io/skills/helpcenter-io-create-help-center-for-new-user.md
- name: helpcenter-io-find-knowledge
  slug: helpcenter-io-find-knowledge
  url: https://artifacts.apis.io/helpcenter-io/skills/helpcenter-io-find-knowledge.md
- name: helpcenter-io-install-widget-and-faq
  slug: helpcenter-io-install-widget-and-faq
  url: https://artifacts.apis.io/helpcenter-io/skills/helpcenter-io-install-widget-and-faq.md
- name: helpcenter-io-maintain-articles
  slug: helpcenter-io-maintain-articles
  url: https://artifacts.apis.io/helpcenter-io/skills/helpcenter-io-maintain-articles.md
- name: helpcenter-io-release-a-change-set
  slug: helpcenter-io-release-a-change-set
  url: https://artifacts.apis.io/helpcenter-io/skills/helpcenter-io-release-a-change-set.md
- name: helpcenter-io-webhook-lifecycle
  slug: helpcenter-io-webhook-lifecycle
  url: https://artifacts.apis.io/helpcenter-io/skills/helpcenter-io-webhook-lifecycle.md
slug: helpcenter-io
tags:
- Company
- Knowledge Base
- Help Center
- Customer Service
- Documentation
- Self-Service
- AI Agents
- MCP
- REST API
- Webhook
website: https://helpcenter.io/
---
