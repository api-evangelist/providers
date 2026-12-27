---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Unified API for Lindo.ai - Includes workspace management, websites, pages, blogs, workflows, credits, and analytics
  name: Unified API
  slug: unified-api
- baseURL: https://api.lindo.ai
  baseurl_source: declared
  description: Unified API for Lindo.ai - Includes workspace management, websites, pages, blogs, workflows, credits, and analytics
  name: Lindo Unified API API
  slug: lindo-unified-api-api
artifact_total: 15
asyncapis:
- description: ''
  name: Lindo Ai Webhooks
  slug: lindo-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/lindo-ai/a2a/lindo-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lindo-ai-a2a.yml
- group: operate
  href: https://artifacts.apis.io/lindo-ai/rate-limits/lindo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lindo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lindo-ai/plans/lindo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lindo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lindo-ai/rules/lindo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lindo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lindo-ai/json-ld/lindo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lindo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lindo-ai/vocabulary/lindo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lindo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lindo-ai/asyncapi/lindo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lindo-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lindo-ai/data-model/lindo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lindo-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/lindo-ai/cli/lindo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/lindo-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/lindo-ai/changelog/lindo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lindo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/lindo-ai/conventions/lindo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lindo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/lindo-ai/errors/lindo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lindo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lindo-ai/conformance/lindo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lindo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lindo-ai/llms/lindo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lindo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lindo-ai/mcp/lindo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lindo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lindo-ai/well-known/lindo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lindo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lindo-ai/hosts/lindo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lindo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lindo-ai/vendors/lindo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lindo-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/lindo-ai/packages/lindo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/lindo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/lindo-ai/packages/lindo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/lindo-ai-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://lindo.ai/automations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lindo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lindo.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lindo.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://lindo.ai/press
- group: start
  title: ''
  type: Login
  url: https://app.lindo.ai/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lindoai
- group: start
  title: ''
  type: GettingStarted
  url: https://lindo.ai/docs/getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lindo.ai/
- group: auth
  href: https://artifacts.apis.io/lindo-ai/security/lindo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lindo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lindo.ai/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lindoai/agent-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lindoai/codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lindoai/lindoai-claude-marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lindoai/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lindoai/lindoai-cli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lindo.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.lindo.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.lindo.ai/.well-known/skills/index.json
created: '2026-11-17'
description: Lindo.ai provides a white‑label AI website builder platform that enables agencies and developers to generate, customize, and deliver client websites automatically. Using large language models, the service can turn business information, Google Business profiles, PDFs, or design files into fully functional, branded sites. Features include AI‑driven content creation, multilingual support, SEO tools, client management, billing, and integration with popular AI agents like Claude and Hermes. The platform targets web‑design agencies, digital‑marketing firms, freelancers, SaaS providers, and entrepreneurs looking to scale website production under their own brand.
image: https://lindo.ai/img/og-image.webp
json_schemas:
- name: BatchBlogStatusResponse
  property_count: 7
  slug: lindo-ai-batch-blog-status-response
- name: BatchWebsiteStatusResponse
  property_count: 7
  slug: lindo-ai-batch-website-status-response
- name: BlogCreateRequest
  property_count: 5
  slug: lindo-ai-blog-create-request
- name: BlogPublishRequest
  property_count: 5
  slug: lindo-ai-blog-publish-request
- name: CreditsResponse
  property_count: 2
  slug: lindo-ai-credits-response
- name: ProductCreateRequest
  property_count: 12
  slug: lindo-ai-product-create-request
jsonld:
- class_count: 120
  name: Lindo Ai Context
  property_count: 138
  slug: lindo-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at status.lindo.ai.
  name: lindo.ai MCP Server
  slug: lindo-ai-mcp-yml
modified: '2026-11-17'
name: lindo.ai
nav: Providers
network: true
overview: 'lindo.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Lindo Unified API API, and 1 more. Tagged areas include Artificial Intelligence, Website Builder, White Label, Automation, and Software-as-a-Service.


  The lindo.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  lindo.ai''s developer surface includes CLI, changelog, pricing, getting-started guide, documentation, and 34 more developer resources.'
plans:
- name: lindo.ai Plans Pricing
  plan_count: 4
  slug: lindo-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: lindo.ai Rate Limits
  slug: lindo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: lindo.ai API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 9
  slug: lindo-ai-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.87
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 43.5
    discoverability: 86.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lindo-ai/lindo-ai-2026-12-08T224745.png
security:
- kind: domain-security
  name: lindo.ai Domain Security
  slug: lindo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lindo-ai
tags:
- Artificial Intelligence
- Website Builder
- White Label
- Automation
- Software-as-a-Service
website: https://lindo.ai/
---
