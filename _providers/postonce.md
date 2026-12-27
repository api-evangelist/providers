---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: verified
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: PostOnce Agentic Access
  operation_count: 22
  slug: postonce-agentic-access
  summary_line: 22 operations · 14 acting
api_count: 1
apis:
- description: Public API for PostOnce paid users
  name: PostOnce Public API
  slug: postonce-public-api
- baseURL: https://postonce.to/api/public
  baseurl_source: declared
  description: The Accounts API from PostOnce — 3 operation(s) for accounts.
  name: PostOnce Accounts API
  phrasing_intents:
  - id: getV1Accounts
    intent: List connected social accounts
    question: Which social accounts are connected to my PostOnce profile?
  - id: deleteV1AccountsById
    intent: Disconnect a social account
    question: How do I disconnect a social account from PostOnce?
  - id: postV1AccountsConnectByPlatform
    intent: Connect a social account
    question: How do I connect a new social account to PostOnce?
  phrasing_ops: 3
  slug: postonce-accounts-api
- baseURL: https://postonce.to/api/public
  baseurl_source: declared
  description: The Drafts API from PostOnce — 2 operation(s) for drafts.
  name: PostOnce Drafts API
  phrasing_intents:
  - id: getV1Drafts
    intent: List my unscheduled drafts
    question: Which drafts have I saved but not scheduled yet?
  - id: postV1Drafts
    intent: Save a draft without scheduling it
    question: How do I save a post idea as a draft without publishing it?
  - id: getV1DraftsById
    intent: Get one unscheduled draft
    question: What content is in a specific draft I saved?
  - id: patchV1DraftsById
    intent: Update, archive or mark a draft ready
    question: How do I change the content of a draft I already saved?
  phrasing_ops: 4
  slug: postonce-drafts-api
- baseURL: https://postonce.to/api/public
  baseurl_source: declared
  description: The Media API from PostOnce — 2 operation(s) for media.
  name: PostOnce Media API
  phrasing_intents:
  - id: postV1MediaUploads
    intent: Create a signed upload URL for a file
    question: How do I upload a photo so I can post it later?
  - id: getV1MediaById
    intent: Get the public URL for an uploaded file
    question: Where can I get the public URL for a file I uploaded?
  phrasing_ops: 2
  slug: postonce-media-api
- baseURL: https://postonce.to/api/public
  baseurl_source: declared
  description: The Posts API from PostOnce — 5 operation(s) for posts.
  name: PostOnce Posts API
  phrasing_intents:
  - id: getV1Posts
    intent: List my posts
    question: What posts have I published through PostOnce?
  - id: postV1Posts
    intent: Post to multiple accounts
    question: How do I post the same content to several connected accounts at once?
  - id: getV1PostsById
    intent: Get a post and its delivery state
    question: Has each of my scheduled posts actually gone out to every account?
  - id: patchV1PostsById
    intent: Edit a scheduled post
    question: Can I change the content of a post before it runs?
  - id: deleteV1PostsById
    intent: Cancel a scheduled post
    question: Can I cancel a scheduled post without deleting its record?
  - id: postV1PostsByIdPublish
    intent: Publish a scheduled post now
    question: How do I publish a scheduled post immediately?
  - id: postV1PostsByIdCancel
    intent: Cancel a scheduled or pending post
    question: Can I call off a scheduled social media post but keep its record?
  - id: postV1PostsByIdTargetsByTargetIdRetry
    intent: Retry one failed destination
    question: Can I retry just the account that failed to deliver a post?
  phrasing_ops: 8
  slug: postonce-posts-api
- baseURL: https://postonce.to/api/public
  baseurl_source: declared
  description: The Workflows API from PostOnce — 2 operation(s) for workflows.
  name: PostOnce Workflows API
  phrasing_intents:
  - id: getV1Workflows
    intent: List future-content workflows
    question: Which cross-post workflows have I set up for future content?
  - id: postV1Workflows
    intent: Create a future-content workflow
    question: How do I auto-cross-post future posts from one account to several others?
  - id: getV1WorkflowsById
    intent: Get a workflow
    question: What source and targets does a specific workflow use?
  - id: putV1WorkflowsById
    intent: Update a workflow
    question: How do I deactivate a workflow without deleting it?
  - id: deleteV1WorkflowsById
    intent: Delete a workflow
    question: How do I delete a workflow and its queued items?
  phrasing_ops: 5
  slug: postonce-workflows-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/postonce/mcp/postonce-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/postonce-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postonce/agentic-access/postonce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postonce-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postonce/finops/postonce-finops.yml
  title: ''
  type: FinOps
  url: finops/postonce-finops.yml
- group: build
  href: https://artifacts.apis.io/postonce/integrations/postonce-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/postonce-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/postonce/capabilities/postonce-capability-edges.yml
  title: PostOnce Business Capability Map
  type: CapabilityMap
  url: capabilities/postonce-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/postonce/rules/postonce-rules.yml
  title: ''
  type: Spectral
  url: rules/postonce-rules.yml
- group: design
  href: https://artifacts.apis.io/postonce/json-ld/postonce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postonce-context.jsonld
- group: design
  href: https://artifacts.apis.io/postonce/vocabulary/postonce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postonce-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postonce/conformance/postonce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postonce-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postonce.to/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postonce.to/privacy-policy
- group: operate
  href: https://artifacts.apis.io/postonce/rate-limits/postonce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postonce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postonce/plans/postonce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postonce-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postonce/data-model/postonce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postonce-data-model.yml
- group: operate
  href: https://artifacts.apis.io/postonce/changelog/postonce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postonce-changelog.yml
- group: design
  href: https://artifacts.apis.io/postonce/conventions/postonce-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postonce-conventions.yml
- group: design
  href: https://artifacts.apis.io/postonce/conventions/postonce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postonce-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postonce/authentication/postonce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postonce-authentication.yml
- group: design
  href: https://artifacts.apis.io/postonce/errors/postonce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postonce-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/postonce/llms/postonce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postonce-llms.txt
- group: other
  href: https://artifacts.apis.io/postonce/a2a/postonce-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/postonce-a2a.yml
- group: agent
  href: https://artifacts.apis.io/postonce/well-known/postonce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postonce-well-known.yml
- group: other
  href: https://artifacts.apis.io/postonce/hosts/postonce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postonce-hosts.yml
- group: other
  href: https://artifacts.apis.io/postonce/vendors/postonce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postonce-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://postonce.to/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postoncehq
- group: auth
  href: https://artifacts.apis.io/postonce/security/postonce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postonce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postonce.to
- group: docs
  title: ''
  type: Documentation
  url: https://docs.postonce.to/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.postonce.to/api-reference/list-accounts
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.postonce.to/getting-started/authentication
- group: operate
  title: ''
  type: Support
  url: https://postonce.to/contact
- group: company
  title: ''
  type: Blog
  url: https://postonce.to/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://postonce.to/pricing
- group: commercial
  href: https://artifacts.apis.io/postonce/terms/postonce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/postonce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/postonce/privacy/postonce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/postonce-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/postonce/ai-preferences/postonce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/postonce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/postonce/data-license/postonce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/postonce-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/tiktok-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/instagram-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/pinterest-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/facebook-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/threads-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/linkedin-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/youtube-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/x-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/postonce-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/bluesky-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postoncehq/sortviral-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.postonce.to/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.postonce.to/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.postonce.to/mcp
  - status: null
    url: https://postonce.to/openapi.json
  - status: 401
    url: https://postonce.to/mcp
  - status: 200
    url: https://postonce.to
  reason: partner-login
  state: gated
created: '2026-10-14'
description: PostOnce is a cross‑posting platform that lets creators and businesses publish content to multiple social media channels from a single dashboard. Users can connect accounts on TikTok, Instagram, YouTube, Facebook, LinkedIn, X, Threads, Bluesky, Pinterest and more, then schedule or instantly push posts across all selected networks. The service offers integrations with tools like ChatGPT, Canva, and n8n, and provides API access for automating workflows, managing media, and tracking performance.
finops:
- has_sources: true
  method: derived
  name: PostOnce Finops
  primary_unit: subscription
  service_category: ''
  slug: postonce-finops
  template: false
image: https://postonce.to/og-image-v3.png?v=1
json_schemas:
- name: Account
  property_count: 9
  slug: postonce-account
- name: ConnectAccountResponse
  property_count: 1
  slug: postonce-connect-account-response
- name: DraftMediaInput
  property_count: 9
  slug: postonce-draft-media-input
- name: Draft
  property_count: 10
  slug: postonce-draft
- name: MediaInput
  property_count: 7
  slug: postonce-media-input
- name: Media
  property_count: 3
  slug: postonce-media
- name: PostTargetInput
  property_count: 3
  slug: postonce-post-target-input
- name: Workflow
  property_count: 13
  slug: postonce-workflow
- name: WorkflowSettings
  property_count: 3
  slug: postonce-workflow-settings
jsonld:
- class_count: 14
  name: Postonce Context
  property_count: 53
  slug: postonce-context
layout: provider
modified: '2026-10-14'
name: PostOnce
nav: Providers
network: true
overview: 'PostOnce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Drafts API, Media API, and 3 more. Tagged areas include Company, Social Media, Automation, and Marketing.


  The PostOnce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostOnce''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 44 more developer resources.'
plans:
- name: PostOnce Plans Pricing
  plan_count: 6
  slug: postonce-plans-pricing
- name: PostOnce Price Estimates
  plan_count: 0
  slug: postonce-price-estimates
random_paper: 35
rate_limits:
- limit_count: 2
  name: PostOnce Rate Limits
  slug: postonce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PostOnce API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 4
  slug: postonce-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.43
  coverage:
    artifact_dirs: 40
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 52.8
    discoverability: 66.7
    operational_transparency: 38.1
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/postonce/postonce-2026-11-03T141425.png
security:
- kind: authentication
  name: PostOnce Authentication
  slug: postonce-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PostOnce Domain Security
  slug: postonce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postonce
tags:
- Company
- Social Media
- Automation
- Marketing
website: https://postonce.to
---
