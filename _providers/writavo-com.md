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
  - rate-limits
  - security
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 154
  human_in_the_loop: 9
  name: Writavo Agentic Access
  operation_count: 267
  slug: writavo-com-agentic-access
  summary_line: 267 operations · 154 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: 'Cookieless visitor analytics for every page that shows your articles. No cookie or storage id: a visitor is a hash under a daily salt. Hosted blogs carry the script; elsewhere paste the `snippet` from'
  name: Writavo Analytics API
  slug: writavo-com-analytics-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: List, create, rotate and revoke API keys.
  name: Writavo API keys API
  slug: writavo-com-api-keys-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: The content spine. Create, edit, organise, publish and schedule.
  name: Writavo Articles API
  slug: writavo-com-articles-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: The byline roster for a Site.
  name: Writavo Authors API
  slug: writavo-com-authors-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: The plan, credits, USD balance, allowances, invoices, credit packs, auto-refill and credit cap. Also balance activity and the overage estimate. Payment details and plan changes are links a person open
  name: Writavo Billing API
  slug: writavo-com-billing-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: The closed taxonomy. Exactly one category per article.
  name: Writavo Categories API
  slug: writavo-com-categories-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: 'Reader comments on articles, off until someone turns them on. Turn on with `PATCH /comments/settings`. The hosted blog shows a form; your own site reads `GET /comments/posts/{slug}` (publishable key) '
  name: Writavo Comments API
  slug: writavo-com-comments-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: Your Site's own content models, such as a Product or a Testimonial. Fields (text, numbers, dates, choices, media, references, components, blocks) with validation. Define them in the dashboard, here, o
  name: Writavo Content types API
  slug: writavo-com-content-types-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: 'How the blog reaches readers: reverse proxy, custom domain, hosted site and branding, headless API or CMS push. A custom domain costs money; publishing the hosted site or pushing to a CMS puts content'
  name: Writavo Delivery API
  slug: writavo-com-delivery-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: Sign-in for command line tools and MCP clients, approved by a person in the dashboard. The only endpoints that take no API key.
  name: Writavo Device sign-in API
  slug: writavo-com-device-sign-in-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: Per-article views, reactions, share clicks and comment counts. Record from your server (`POST /engagement/events`), read one or up to 50 (`GET /engagement/posts/{slug}`, `GET /engagement/posts?slugs=`
  name: Writavo Engagement API
  slug: writavo-com-engagement-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: The content of your content types. Drafts until published, schedulable to publish and unpublish, fully versioned, and counted as documents on the CMS meter. Publishable keys read published entries onl
  name: Writavo Entries API
  slug: writavo-com-entries-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: Article formats (the SEO blueprints the AI follows) and each pipeline stage's prompt. Read the defaults, override one per Site, or reset it.
  name: Writavo Formats and prompts API
  slug: writavo-com-formats-and-prompts-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: 'Import a whole blog, or keep pushing articles from another system. Send a Writavo Import Format document (https://writavo.com/schemas/import-v1.json), check the dry run, then start it; it runs server '
  name: Writavo Imports API
  slug: writavo-com-imports-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: 'Reports and logs: the Site overview, costs per Site and article, taxonomy counts, and the function, audit and AI agent call logs.'
  name: Writavo Insights API
  slug: writavo-com-insights-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: The media library. Two step upload, then registration.
  name: Writavo Media API
  slug: writavo-com-media-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: Connectivity, Site information, article formats, limits and usage.
  name: Writavo Meta API
  slug: writavo-com-meta-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: The organisation's name and your role. AI agent controls are readable here; only a person changes them, in the dashboard.
  name: Writavo Organisation API
  slug: writavo-com-organisation-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: 'Link outreach, read only: readiness, mailbox, contacts, campaigns and threads. Holds outsiders'' personal data. Policy acceptance and mailbox setup happen in the dashboard.'
  name: Writavo Outreach API
  slug: writavo-com-outreach-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: 'The AI generation engine: runs, the content plan, configuration and AI rewrites. Runs, turning the pipeline on or up, and rewrites spend credits (`x-spends-credits`).'
  name: Writavo Pipeline API
  slug: writavo-com-pipeline-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: 'Old URLs and where they now send readers. Each answers 301 where the URL would 404 (hosted site, custom domain, reverse proxy). Changing a published article, category or tag slug adds one. Import old '
  name: Writavo Redirects API
  slug: writavo-com-redirects-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: 'The SEO suite: metrics, competitors, tracked keywords and alerts, content gaps and links. Also LLM mentions, engagement, backlinks, disavow and link opportunities. Reads and curation are free; the sev'
  name: Writavo SEO API
  slug: writavo-com-seo-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: The Site's name, primary domain, locale, niche, timezone and knowledge profile. The profile is the brand voice, product and audience the AI writes for.
  name: Writavo Site settings API
  slug: writavo-com-site-settings-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: The cross cutting taxonomy. Many tags per article.
  name: Writavo Tags API
  slug: writavo-com-tags-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: Members, invites, roles and permissions. An AI agent needs approval for every change, and can never change the access of the person it acts for or anything about ownership.
  name: Writavo Team API
  slug: writavo-com-team-api
- baseURL: https://api.writavo.com/v1
  baseurl_source: declared
  description: Signed HTTPS POSTs to your endpoint when content changes, from the API or the dashboard.
  name: Writavo Webhooks API
  slug: writavo-com-webhooks-api
artifact_total: 46
asyncapis:
- description: ''
  name: Writavo Com Webhooks
  slug: writavo-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/writavo-com/capabilities/writavo-com-capability-edges.yml
  title: Writavo Business Capability Map
  type: CapabilityMap
  url: capabilities/writavo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/writavo-com/agentic-access/writavo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/writavo-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/writavo-com/rate-limits/writavo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/writavo-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/writavo-com/plans/writavo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/writavo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/writavo-com/rules/writavo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/writavo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/writavo-com/json-ld/writavo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/writavo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/writavo-com/vocabulary/writavo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/writavo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/writavo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/writavo-com/asyncapi/writavo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/writavo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/writavo-com/data-model/writavo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/writavo-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/writavo-com/cli/writavo-com-cli.yml
  title: ''
  type: CLI
  url: cli/writavo-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/writavo-com/changelog/writavo-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/writavo-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/writavo-com/conventions/writavo-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/writavo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/writavo-com/conventions/writavo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/writavo-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/writavo-com/security/writavo-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/writavo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/writavo-com/authentication/writavo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/writavo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/writavo-com/errors/writavo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/writavo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/writavo-com/conformance/writavo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/writavo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/writavo-com/llms/writavo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/writavo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/writavo-com/well-known/writavo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/writavo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/writavo-com/hosts/writavo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/writavo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/writavo-com/vendors/writavo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/writavo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://writavo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://writavo.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://writavo.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://writavo.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://writavo.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://writavo.com/docs/api
- group: auth
  href: https://artifacts.apis.io/writavo-com/security/writavo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/writavo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/writavo-com/security/writavo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/writavo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://writavo.com/
created: '2026-11-28'
description: Writavo provides an SEO‑focused content automation platform that lets businesses generate, edit, and publish articles at scale. It offers a headless API, MCP server, CLI, and integrations with WordPress, Ghost, and custom stacks. Users can manage keywords, research, and AI‑assisted writing, while retaining control over branding and publishing workflows. The service includes analytics, content lifecycle tools, and webhooks for real‑time updates, targeting founders, marketing teams, and agencies.
image: https://writavo.com/opengraph-image?e0ae5e38b9657885
json_schemas:
- name: ArticleCreate
  property_count: 30
  slug: writavo-com-article-create
- name: Article
  property_count: 41
  slug: writavo-com-article
- name: ArticleUpdate
  property_count: 30
  slug: writavo-com-article-update
- name: InternalLinkReport
  property_count: 10
  slug: writavo-com-internal-link-report
- name: LinkExchange
  property_count: 20
  slug: writavo-com-link-exchange
- name: VisitorAnalytics
  property_count: 6
  slug: writavo-com-visitor-analytics
jsonld:
- class_count: 120
  name: Writavo Com Context
  property_count: 380
  slug: writavo-com-context
layout: provider
modified: '2026-11-28'
name: Writavo
nav: Providers
network: true
overview: 'Writavo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Analytics API, API keys API, Articles API, and 23 more. Tagged areas include Company, SEO, Content Automation, Marketing, and Software-as-a-Service.


  The Writavo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Writavo''s developer surface includes CLI, changelog, authentication, documentation, pricing, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: Writavo Plans Pricing
  plan_count: 5
  slug: writavo-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 8
  name: Writavo Rate Limits
  slug: writavo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Writavo API Rules
  rule_count: 73
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 13
  slug: writavo-com-rules
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 58.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.02
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: Writavo Authentication
  slug: writavo-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Writavo Domain Security
  slug: writavo-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Writavo Vulnerability Disclosure
  slug: writavo-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: writavo-com-create-import
  slug: writavo-com-create-import
  url: https://artifacts.apis.io/writavo-com/skills/writavo-com-create-import.md
- name: writavo-com-manage-webhooks
  slug: writavo-com-manage-webhooks
  url: https://artifacts.apis.io/writavo-com/skills/writavo-com-manage-webhooks.md
- name: writavo-com-publish-hosted-blog
  slug: writavo-com-publish-hosted-blog
  url: https://artifacts.apis.io/writavo-com/skills/writavo-com-publish-hosted-blog.md
- name: writavo-com-review-billing
  slug: writavo-com-review-billing
  url: https://artifacts.apis.io/writavo-com/skills/writavo-com-review-billing.md
- name: writavo-com-setup-and-report-analytics
  slug: writavo-com-setup-and-report-analytics
  url: https://artifacts.apis.io/writavo-com/skills/writavo-com-setup-and-report-analytics.md
slug: writavo-com
tags:
- Company
- SEO
- Content Automation
- Marketing
- Software-as-a-Service
website: https://writavo.com/
---
