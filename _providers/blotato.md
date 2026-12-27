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
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Blotato Agentic Access
  operation_count: 55
  slug: blotato-agentic-access
  summary_line: 55 operations · 18 acting
api_count: 1
apis:
- baseURL: https://backend.blotato.com
  baseurl_source: declared
  description: Look up the authenticated user, plan usage and connected social accounts, and list the pages, boards, channels and locations each account can post to.
  name: Blotato Accounts API
  slug: blotato-accounts-api
- baseURL: https://backend.blotato.com
  baseurl_source: declared
  description: Endpoints related to social media analytics for published posts.
  name: Blotato Analytics API
  slug: blotato-analytics-api
- baseURL: https://backend.blotato.com
  baseurl_source: declared
  description: Endpoints related to DM automations, which send a direct message in response to a comment or message on a connected social account.
  name: Blotato Automations API
  slug: blotato-automations-api
- baseURL: https://backend.blotato.com
  baseurl_source: declared
  description: Endpoints related to credits, credit balance, and credit purchases.
  name: Blotato Billing API
  slug: blotato-billing-api
- baseURL: https://backend.blotato.com
  baseurl_source: declared
  description: Endpoints related to reading and posting comments on social posts.
  name: Blotato Comments API
  slug: blotato-comments-api
- baseURL: https://backend.blotato.com
  baseurl_source: declared
  description: Endpoints related to reading and sending direct messages on connected social media accounts.
  name: Blotato Messaging API
  slug: blotato-messaging-api
- baseURL: https://backend.blotato.com
  baseurl_source: declared
  description: Upload media, publish and schedule posts, manage scheduled posts and recurring weekly schedule slots, find the next open slot, and extract source content.
  name: Blotato Publishing API
  slug: blotato-publishing-api
- baseURL: https://backend.blotato.com
  baseurl_source: declared
  description: Endpoints related to video creation and management.
  name: Blotato Video API
  slug: blotato-video-api
artifact_total: 27
collections:
- collection_type: open
  name: Blotato Accounts API
  slug: open-blotato-accounts-api
- collection_type: open
  name: Blotato Accounts Media API
  slug: open-blotato-media-api
- collection_type: open
  name: Blotato Accounts Posts API
  slug: open-blotato-posts-api
- collection_type: open
  name: Blotato Accounts Visuals API
  slug: open-blotato-visuals-api
- collection_type: open
  name: Blotato API
  slug: open-blotato
common:
- group: design
  href: https://artifacts.apis.io/blotato/rules/blotato-rules.yml
  title: ''
  type: Spectral
  url: rules/blotato-rules.yml
- group: design
  href: https://artifacts.apis.io/blotato/vocabulary/blotato-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blotato-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blotato/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blotato/conventions/blotato-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blotato-conventions.yml
- group: design
  href: https://artifacts.apis.io/blotato/lifecycle/blotato-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blotato-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blotato/errors/blotato-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/blotato-error-codes.yml
- group: design
  href: https://artifacts.apis.io/blotato/errors/blotato-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blotato-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blotato/conformance/blotato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blotato-conformance.yml
- group: other
  href: https://artifacts.apis.io/blotato/overlays/blotato-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blotato-accounts-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/blotato/llms/blotato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blotato-llms.txt
- group: build
  href: https://artifacts.apis.io/blotato/mcp/blotato-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/blotato-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blotato/mcp/blotato-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blotato-mcp.yml
- group: agent
  href: https://artifacts.apis.io/blotato/well-known/blotato-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blotato-well-known.yml
- group: other
  href: https://artifacts.apis.io/blotato/hosts/blotato-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blotato-hosts.yml
- group: build
  href: https://artifacts.apis.io/blotato/integrations/blotato-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/blotato-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blotato/vendors/blotato-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blotato-vendors.yml
- group: build
  href: https://artifacts.apis.io/blotato/packages/blotato-packages.yml
  title: ''
  type: SDKs
  url: packages/blotato-packages.yml
- group: build
  href: https://artifacts.apis.io/blotato/packages/blotato-packages.yml
  title: ''
  type: Packages
  url: packages/blotato-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.blotato.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blotato.com/pricing
- group: other
  href: https://artifacts.apis.io/blotato/capabilities/blotato-capability-edges.yml
  title: Blotato Business Capability Map
  type: X-CapabilityMap
  url: capabilities/blotato-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blotato/agentic-access/blotato-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blotato-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blotato/security/blotato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blotato-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blotato/authentication/blotato-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blotato-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blotato-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blotato
- group: company
  title: ''
  type: Website
  url: https://www.blotato.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.blotato.com/
- group: commercial
  href: https://artifacts.apis.io/blotato/plans/blotato-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blotato-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blotato/rate-limits/blotato-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blotato-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blotato/finops/blotato-finops.yml
  title: ''
  type: FinOps
  url: finops/blotato-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.blotato.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blotato-inc/blotato-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.blotato.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://blotato.com/.well-known/agent-skills/index.json
- group: docs
  title: ''
  type: APIReference
  url: https://help.blotato.com/rest-api-reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://help.blotato.com/start-with-an-ai-agent/start
- group: operate
  title: ''
  type: Support
  url: https://help.blotato.com/support/get-support
- group: start
  title: ''
  type: SignUp
  url: https://my.blotato.com/signup
- group: start
  title: ''
  type: Login
  url: https://my.blotato.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blotato.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blotato.com/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/integrationsblotato-7605102/blotato
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.blotato.com/privacy-policy
created: '2026-06-25'
description: Blotato is an AI content-creation and social-media publishing platform. Its REST API lets automation and AI-agent builders upload media, publish and schedule posts, manage weekly posting slots, generate videos and visuals from templates, and read analytics across X, LinkedIn, Facebook, Instagram, Pinterest, TikTok, Threads, Bluesky, YouTube, Slack, Discord, Google Business Profile and Telegram. It also handles comments, direct messages and DM automations on Instagram and Facebook. A hosted, authenticated MCP server serves AI agents. API and MCP access comes with the paid Solo, Team and Agency plans, not the free trial.
finops:
- has_sources: true
  method: generated
  name: Blotato Finops
  primary_unit: ''
  service_category: Web and Application Services
  slug: blotato-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blotato.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.blotato.com over HTTP requiring OAuth; 35 tools listed.
  name: Blotato MCP Server
  slug: blotato
modified: '2026-12-24'
name: Blotato
nav: Providers
network: true
overview: 'Blotato publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Analytics API, Automations API, and 5 more. Tagged areas include Social Media, Publishing, AI Content, Automation, and Content Creation.


  The Blotato catalog on APIs.io includes 1 Spectral governance ruleset.


  Blotato''s developer surface includes pricing, authentication, documentation, engineering blog, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: Blotato Plans Pricing
  plan_count: 3
  slug: blotato-plans-pricing
- name: Blotato Price Estimates
  plan_count: 0
  slug: blotato-price-estimates
random_paper: 37
rate_limits:
- limit_count: 26
  name: Blotato Rate Limits
  slug: blotato-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Blotato API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: blotato-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.7
  coverage:
    artifact_dirs: 31
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.3
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 65.1
    discoverability: 86.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blotato/blotato-2026-07-25T203418.png
security:
- kind: authentication
  name: Blotato Authentication
  slug: blotato-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Blotato Domain Security
  slug: blotato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: blotato-change-or-cancel-a-scheduled-post
  slug: blotato-change-or-cancel-a-scheduled-post
  url: https://artifacts.apis.io/blotato/skills/blotato-change-or-cancel-a-scheduled-post.md
- name: blotato-create-a-visual-from-a-template
  slug: blotato-create-a-visual-from-a-template
  url: https://artifacts.apis.io/blotato/skills/blotato-create-a-visual-from-a-template.md
- name: blotato-manage-weekly-schedule-slots
  slug: blotato-manage-weekly-schedule-slots
  url: https://artifacts.apis.io/blotato/skills/blotato-manage-weekly-schedule-slots.md
- name: blotato-publish-a-post
  slug: blotato-publish-a-post
  url: https://artifacts.apis.io/blotato/skills/blotato-publish-a-post.md
- name: blotato-social-media-agent-guide
  slug: blotato-social-media-agent-guide
  url: https://artifacts.apis.io/blotato/skills/blotato-social-media-agent-guide.md
slug: blotato
tags:
- Social Media
- Publishing
- AI Content
- Automation
- Content Creation
website: https://www.blotato.com/
---
