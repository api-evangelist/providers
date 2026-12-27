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
  - sandbox
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
  score: 66.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 1
  name: Neural Draft Agentic Access
  operation_count: 111
  slug: neuraldraft-io-agentic-access
  summary_line: 111 operations · 64 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server for Claude, ChatGPT, Codex, Claude Code and Cursor. Users sign in with Google or an emailed code (OAuth, scope mcp); it adds hosting tools such as deploy_site, rollback_site and conn
  name: Neural Draft Hosted MCP Connector
  slug: neural-draft-hosted-mcp-connector
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Full blog engine — posts, categories, tags, scheduling, multi-language translation, AI authoring pipeline.
  name: Neural Draft Blog API
  slug: neuraldraft-io-blog-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Booking pillar — bookable services, weekly availability, slot lookup, bookings (admin + public), embeddable widget.
  name: Neural Draft Booking API
  slug: neuraldraft-io-booking-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Canonical brand context — voice, colors, fonts, audience, content tone. This is the single source of truth that the MCP server's `brand://current` resource exposes to AI codegen tools.
  name: Neural Draft Brand API
  slug: neuraldraft-io-brand-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: 'Commerce — products, variants, categories, orders, checkout. Card payments: connect Stripe in the admin under Shop → Payouts.'
  name: Neural Draft Commerce API
  slug: neuraldraft-io-commerce-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Editable HTML chunks registered by AI codegen tools during a build session. A registered component becomes editable in the project's admin UI.
  name: Neural Draft Components API
  slug: neuraldraft-io-components-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: The CMS pillar. Translation keys map `dot.notation` keys to per-language values. Use `bulk` for build-time fetches of many keys at once.
  name: Neural Draft Content API
  slug: neuraldraft-io-content-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Lead-capture surfaces — newsletter subscribe and contact-form submit. Public submit endpoints (no auth, project resolved via `X-NeuralDraft-Project-Key` or `?project_id=`); admin list/delete endpoints
  name: Neural Draft Forms API
  slug: neuraldraft-io-forms-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Named, ordered image collections. One `slug` per gallery, an `items` array of `{url, alt}` (max 200). Updates are full-replace — fetch, mutate, send the complete new list back. Use for carousels, look
  name: Neural Draft Galleries API
  slug: neuraldraft-io-galleries-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Liveness, version, and the runtime OpenAPI document.
  name: Neural Draft Health API
  slug: neuraldraft-io-health-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Brand-consistent image generation, replacement, and resolution by key.
  name: Neural Draft Images API
  slug: neuraldraft-io-images-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Async work tracking. Every long-running AI op (blog gen, image gen, translation, content plan, website gen) returns a Job. Poll or stream.
  name: Neural Draft Jobs API
  slug: neuraldraft-io-jobs-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Multi-page authoring with per-page SEO meta (meta_title, meta_description, og_*, canonical_url). Pages live alongside the components that render them.
  name: Neural Draft Pages API
  slug: neuraldraft-io-pages-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Project (formerly "tenant") metadata, API key management, and credit usage. Every API key resolves to exactly one project.
  name: Neural Draft Projects API
  slug: neuraldraft-io-projects-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Social pillar — multi-platform post generation, scheduling, publishing, OAuth account connections.
  name: Neural Draft Social API
  slug: neuraldraft-io-social-api
- baseURL: https://api.neuraldraft.io/v1
  baseurl_source: declared
  description: Outgoing webhooks. Subscribe a URL to events your project cares about. All deliveries signed with HMAC-SHA256.
  name: Neural Draft Webhooks API
  slug: neuraldraft-io-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Neuraldraft Io Webhooks
  slug: neuraldraft-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/neuraldraft-io/agentic-access/neuraldraft-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neuraldraft-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/neuraldraft-io/rate-limits/neuraldraft-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neuraldraft-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neuraldraft-io/plans/neuraldraft-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neuraldraft-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/rules/neuraldraft-io-rules.yml
  title: ''
  type: Spectral
  url: rules/neuraldraft-io-rules.yml
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/json-ld/neuraldraft-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neuraldraft-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/vocabulary/neuraldraft-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neuraldraft-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/neuraldraft-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/asyncapi/neuraldraft-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/neuraldraft-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/data-model/neuraldraft-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neuraldraft-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/components/neuraldraft-io-components.yml
  title: ''
  type: Components
  url: components/neuraldraft-io-components.yml
- group: operate
  href: https://artifacts.apis.io/neuraldraft-io/changelog/neuraldraft-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neuraldraft-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/conventions/neuraldraft-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/neuraldraft-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/conventions/neuraldraft-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neuraldraft-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/neuraldraft-io/sandbox/neuraldraft-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/neuraldraft-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://neuraldraft.io/claude
- group: auth
  href: https://artifacts.apis.io/neuraldraft-io/scopes/neuraldraft-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/neuraldraft-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.neuraldraft.io/errors
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/lifecycle/neuraldraft-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neuraldraft-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/errors/neuraldraft-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neuraldraft-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neuraldraft-io/conformance/neuraldraft-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neuraldraft-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neuraldraft-io/llms/neuraldraft-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuraldraft-io-llms.txt
- group: other
  href: https://artifacts.apis.io/neuraldraft-io/a2a/neuraldraft-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/neuraldraft-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/neuraldraft-io/mcp/neuraldraft-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/neuraldraft-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/neuraldraft-io/mcp/neuraldraft-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neuraldraft-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/neuraldraft-io/well-known/neuraldraft-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neuraldraft-io-security.txt
- group: agent
  href: https://artifacts.apis.io/neuraldraft-io/well-known/neuraldraft-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuraldraft-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/neuraldraft-io/hosts/neuraldraft-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neuraldraft-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/neuraldraft-io/integrations/neuraldraft-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/neuraldraft-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/neuraldraft-io/vendors/neuraldraft-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/neuraldraft-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/neuraldraft-io/packages/neuraldraft-io-packages.yml
  title: ''
  type: SDKs
  url: packages/neuraldraft-io-packages.yml
- group: build
  href: https://artifacts.apis.io/neuraldraft-io/packages/neuraldraft-io-packages.yml
  title: ''
  type: Packages
  url: packages/neuraldraft-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/neuraldraft-io/authentication/neuraldraft-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neuraldraft-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/neuraldraft-io/security/neuraldraft-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neuraldraft-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neuraldraft-io/security/neuraldraft-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuraldraft-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuraldraft.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://neuraldraft.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.neuraldraft.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.neuraldraft.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.neuraldraft.io/quickstart
- group: operate
  title: ''
  type: Support
  url: https://neuraldraft.io/support
- group: company
  title: ''
  type: Blog
  url: https://blog.neuraldraft.io/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/vbalagovic/neuraldraft-sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://neuraldraft.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.neuraldraft.io/register
- group: start
  title: ''
  type: Login
  url: https://neuraldraft.io/admin/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neuraldraft.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neuraldraft.io/en/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://neuraldraft.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.neuraldraft.io
- group: build
  title: ''
  type: Integrations
  url: https://neuraldraft.io/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://neuraldraft.io/en/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://neuraldraft.io/pricing
created: '2026-12-25'
description: 'Neural Draft (Neural Draft Ltd, UK) is the backend and hosting for websites built with AI assistants such as Claude, ChatGPT, Codex or your own code. Each workspace is one business with its own database: hosted sites with rollback, editable texts and pictures, a blog, bookings, forms, a newsletter, a shop with Stripe checkout, languages, custom domains and social publishing. Developers reach it through a REST Project API (api.neuraldraft.io/v1), the @neuraldraft/sdk TypeScript SDK, the @neuraldraft/mcp developer MCP server, a hosted OAuth MCP connector, nd.js embeddable blocks and signed webhooks.'
image: https://neuraldraft.io/favicon.ico
json_schemas:
- name: BookableService
  property_count: 24
  slug: neuraldraft-io-bookable-service
- name: Booking
  property_count: 19
  slug: neuraldraft-io-booking
- name: Brand
  property_count: 10
  slug: neuraldraft-io-brand
- name: Order
  property_count: 25
  slug: neuraldraft-io-order
- name: Product
  property_count: 22
  slug: neuraldraft-io-product
- name: SocialPost
  property_count: 12
  slug: neuraldraft-io-social-post
jsonld:
- class_count: 67
  name: Neuraldraft Io Context
  property_count: 203
  slug: neuraldraft-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at neuraldraft.io requiring OAuth; 56 tools listed.
  name: Neural Draft MCP Server
  slug: neuraldraft-io-mcp-yml
modified: '2026-12-25'
name: Neural Draft
nav: Providers
network: true
overview: 'Neural Draft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Blog API, Booking API, Brand API, and 13 more. Tagged areas include Company, Website Hosting, CMS, Blogging, and Booking.


  The Neural Draft catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Neural Draft''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 45 more developer resources.'
plans:
- name: Neural Draft Plans Pricing
  plan_count: 4
  slug: neuraldraft-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 9
  name: Neural Draft Rate Limits
  slug: neuraldraft-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Neural Draft API Rules
  rule_count: 69
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 10
  slug: neuraldraft-io-rules
scopes:
- name: Neural Draft Scopes
  scope_count: 35
  slug: neuraldraft-io-scopes
  summary_line: 35 scopes
score:
  band: exemplar
  composite: 75.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.23
      facet: regulatory
      mean: 15.1
      score: 43.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 70.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.01
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 85.8
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Neural Draft Authentication
  slug: neuraldraft-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Neural Draft Domain Security
  slug: neuraldraft-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Neural Draft Vulnerability Disclosure
  slug: neuraldraft-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: neuraldraft-io-edit-site-texts
  slug: neuraldraft-io-edit-site-texts
  url: https://artifacts.apis.io/neuraldraft-io/skills/neuraldraft-io-edit-site-texts.md
- name: neuraldraft-io-publish-blog-post
  slug: neuraldraft-io-publish-blog-post
  url: https://artifacts.apis.io/neuraldraft-io/skills/neuraldraft-io-publish-blog-post.md
- name: neuraldraft-io-subscribe-webhooks
  slug: neuraldraft-io-subscribe-webhooks
  url: https://artifacts.apis.io/neuraldraft-io/skills/neuraldraft-io-subscribe-webhooks.md
- name: neuraldraft-io-take-a-booking
  slug: neuraldraft-io-take-a-booking
  url: https://artifacts.apis.io/neuraldraft-io/skills/neuraldraft-io-take-a-booking.md
slug: neuraldraft-io
tags:
- Company
- Website Hosting
- CMS
- Blogging
- Booking
- E-Commerce
- MCP
- Artificial Intelligence
- Headless CMS
- Webhook
website: https://neuraldraft.io/
---
