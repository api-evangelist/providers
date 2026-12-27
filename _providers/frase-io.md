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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 1
  name: Frase Agentic Access
  operation_count: 187
  slug: frase-io-agentic-access
  summary_line: 187 operations · 98 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Track brand visibility across AI platforms
  name: Frase AI Visibility API
  slug: frase-io-ai-visibility-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Google Search Console and performance data
  name: Frase Analytics API
  slug: frase-io-analytics-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: 'Frase Answers: ask the site''s knowledge base a question (SSE streaming)'
  name: Frase Answers API
  slug: frase-io-answers-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Repurpose an article into channel-native assets (LinkedIn carousel, X thread, newsletter, Instagram carousel)
  name: Frase Atomizations API
  slug: frase-io-atomizations-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Client telemetry ingest (MCP tool invocations) - distinct from Audits (site audits)
  name: Frase Audit API
  slug: frase-io-audit-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Site audits and SEO analysis
  name: Frase Audits API
  slug: frase-io-audits-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Brand governance bundle and terminology checks for on-brand authoring
  name: Frase Brand API
  slug: frase-io-brand-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Content briefs and outlines
  name: Frase Briefs API
  slug: frase-io-briefs-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Topic clusters that organize content and briefs by theme
  name: Frase Clusters API
  slug: frase-io-clusters-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Frase CMS post management and bulk import
  name: Frase CMS API
  slug: frase-io-cms-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: The CMS Delivery (Public) API from Frase — 2 operation(s) for cms delivery (public).
  name: Frase CMS Delivery (Public) API
  slug: frase-io-cms-delivery-public-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: List, resolve, and request AI comments on content articles
  name: Frase Comments API
  slug: frase-io-comments-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Competitive page analysis and gap identification
  name: Frase Competitive Analysis API
  slug: frase-io-competitive-analysis-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Manage generated content articles
  name: Frase Content API
  slug: frase-io-content-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Async job status tracking
  name: Frase Jobs API
  slug: frase-io-jobs-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Legacy API endpoints for backward compatibility
  name: Frase Legacy API
  slug: frase-io-legacy-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: The Next actions API from Frase — 1 operation(s) for next actions.
  name: Frase Next actions API
  slug: frase-io-next-actions-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Unified opportunity list across all discovery sources
  name: Frase Opportunities API
  slug: frase-io-opportunities-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Content optimization suggestions
  name: Frase Optimizations API
  slug: frase-io-optimizations-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Content playbooks for structured content workflows
  name: Frase Playbooks API
  slug: frase-io-playbooks-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: AI-powered research
  name: Frase Research API
  slug: frase-io-research-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Content rules for automated quality checks
  name: Frase Rules API
  slug: frase-io-rules-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: SERP analysis and competitor research
  name: Frase SERP API
  slug: frase-io-serp-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Per-site health rollups derived from the latest audit
  name: Frase Site Health API
  slug: frase-io-site-health-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Manage websites
  name: Frase Sites API
  slug: frase-io-sites-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Content templates for standardized outlines and formatting
  name: Frase Templates API
  slug: frase-io-templates-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: The Usage API from Frase — 2 operation(s) for usage.
  name: Frase Usage API
  slug: frase-io-usage-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Webhook subscriptions for event notifications
  name: Frase Webhooks API
  slug: frase-io-webhooks-api
- baseURL: https://next.frase.io/api/v1
  baseurl_source: declared
  description: Manage content rule sets for automated content evaluation
  name: Frase Rulesets API
  slug: frase-io-rulesets-api
artifact_total: 75
common:
- group: other
  href: https://artifacts.apis.io/frase-io/capabilities/frase-io-capability-edges.yml
  title: Frase Business Capability Map
  type: CapabilityMap
  url: capabilities/frase-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/frase-io/agentic-access/frase-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frase-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/frase-io/plans/frase-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frase-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/frase-io/rules/frase-io-rules.yml
  title: ''
  type: Spectral
  url: rules/frase-io-rules.yml
- group: design
  href: https://artifacts.apis.io/frase-io/json-ld/frase-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frase-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/frase-io/vocabulary/frase-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frase-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/frase-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frase-io/data-model/frase-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frase-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/frase-io/changelog/frase-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/frase-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/frase-io/conventions/frase-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/frase-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/frase-io/conventions/frase-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/frase-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/frase-io/errors/frase-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frase-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/frase-io/conformance/frase-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frase-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frase-io/llms/frase-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frase-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/frase-io/well-known/frase-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frase-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/frase-io/hosts/frase-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frase-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/frase-io/vendors/frase-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frase-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frase.io/company/terms
- group: start
  title: ''
  type: SignUp
  url: https://signin-next.frase.io/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.frase.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frase.io/company/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.frase.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.frase.io/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.frase.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.frase.io/get-started/readme
- group: docs
  title: ''
  type: Documentation
  url: https://docs.frase.io/
- group: docs
  title: ''
  type: APIReference
  url: https://next.frase.io/api/docs
- group: auth
  href: https://artifacts.apis.io/frase-io/authentication/frase-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frase-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/frase-io/security/frase-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frase-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frase.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://frase.io/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://frase.io/openapi.json
  - status: null
    url: https://next.frase.io/openapi.json
  - status: 401
    url: https://next.frase.io/api/mcp
  - status: 200
    url: https://frase.io/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: Frase offers a platform that lets content marketers, SEO teams, agencies and enterprises create, optimize and maintain website content for Google search and AI‑driven search results. The service includes tools for SEO research, topic clustering, site audits, AI‑generated drafts in a brand voice, and publishing to various CMSs. It also monitors rankings, AI visibility and provides automated fix suggestions.
image: https://www.frase.io/api/og?title=Rank+on+Google.&titleGreen=Get+cited+by+AI.&sub=Frase+runs+the+whole+content+loop%3A+research%2C+write%2C+optimize%2C+publish%2C+and+monitor.&pills=SEO%2CGEO%2CAI+Visibility
json_schemas:
- name: BoilerplateBlock
  property_count: 5
  slug: frase-io-boilerplate-block
- name: BriefSection
  property_count: 10
  slug: frase-io-brief-section
- name: CmsDeliveryPost
  property_count: 25
  slug: frase-io-cms-delivery-post
- name: CmsPostInput
  property_count: 16
  slug: frase-io-cms-post-input
- name: CmsPost
  property_count: 22
  slug: frase-io-cms-post
- name: CmsPostUpdateInput
  property_count: 13
  slug: frase-io-cms-post-update-input
- name: Comment
  property_count: 16
  slug: frase-io-comment
- name: ContentExport
  property_count: 29
  slug: frase-io-content-export
- name: ContentOutlineSection
  property_count: 5
  slug: frase-io-content-outline-section
- name: Content
  property_count: 36
  slug: frase-io-content
- name: ContentStatus
  property_count: 8
  slug: frase-io-content-status
- name: CreateSiteInput
  property_count: 3
  slug: frase-io-create-site-input
- name: Fact
  property_count: 10
  slug: frase-io-fact
- name: IndustryBenchmarkPayload
  property_count: 5
  slug: frase-io-industry-benchmark-payload
- name: JobStatus
  property_count: 9
  slug: frase-io-job-status
- name: PaginatedContent
  property_count: 3
  slug: frase-io-paginated-content
- name: PaginatedRuleSets
  property_count: 3
  slug: frase-io-paginated-rule-sets
- name: PaginatedRules
  property_count: 3
  slug: frase-io-paginated-rules
- name: PaginatedSites
  property_count: 3
  slug: frase-io-paginated-sites
- name: PaginatedTemplates
  property_count: 3
  slug: frase-io-paginated-templates
- name: Pagination
  property_count: 4
  slug: frase-io-pagination
- name: Playbook
  property_count: 10
  slug: frase-io-playbook
- name: PlaybookSummary
  property_count: 9
  slug: frase-io-playbook-summary
- name: RequestedAiComment
  property_count: 7
  slug: frase-io-requested-ai-comment
- name: Research
  property_count: 16
  slug: frase-io-research
- name: RuleDetail
  property_count: 10
  slug: frase-io-rule-detail
- name: RuleSetDetail
  property_count: 9
  slug: frase-io-rule-set-detail
- name: SERPAnalysis
  property_count: 7
  slug: frase-io-serpanalysis
- name: SiteCreated
  property_count: 6
  slug: frase-io-site-created
- name: TemplateFieldDefaults
  property_count: 5
  slug: frase-io-template-field-defaults
- name: Template
  property_count: 15
  slug: frase-io-template
- name: TemplateSectionDef
  property_count: 6
  slug: frase-io-template-section-def
- name: UsageDenial
  property_count: 5
  slug: frase-io-usage-denial
- name: UsageMeter
  property_count: 6
  slug: frase-io-usage-meter
- name: UsageResource
  property_count: 4
  slug: frase-io-usage-resource
- name: WebhookWithSecret
  property_count: 7
  slug: frase-io-webhook-with-secret
jsonld:
- class_count: 58
  name: Frase Io Context
  property_count: 214
  slug: frase-io-context
layout: provider
modified: '2026-11-08'
name: Frase
nav: Providers
network: true
overview: 'Frase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including AI Visibility API, Analytics API, Answers API, and 26 more. Tagged areas include SEO, Content Optimization, AI Content, Site Audit, and Content Management.


  The Frase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Frase''s developer surface includes changelog, signup flow, pricing, engineering blog, getting-started guide, documentation, API reference, and 24 more developer resources.'
plans:
- name: Frase Plans Pricing
  plan_count: 4
  slug: frase-io-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Frase API Rules
  rule_count: 66
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 10
  slug: frase-io-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.99
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 23.8
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/frase-io/frase-io-2026-12-08T210721.png
security:
- kind: authentication
  name: Frase Authentication
  slug: frase-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Frase Domain Security
  slug: frase-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: frase-io-create-and-apply-template
  slug: frase-io-create-and-apply-template
  url: https://artifacts.apis.io/frase-io/skills/frase-io-create-and-apply-template.md
- name: frase-io-create-and-export-brief
  slug: frase-io-create-and-export-brief
  url: https://artifacts.apis.io/frase-io/skills/frase-io-create-and-export-brief.md
- name: frase-io-generate-and-publish-content
  slug: frase-io-generate-and-publish-content
  url: https://artifacts.apis.io/frase-io/skills/frase-io-generate-and-publish-content.md
- name: frase-io-manage-cms-token
  slug: frase-io-manage-cms-token
  url: https://artifacts.apis.io/frase-io/skills/frase-io-manage-cms-token.md
slug: frase-io
tags:
- SEO
- Content Optimization
- AI Content
- Site Audit
- Content Management
website: https://frase.io/
---
