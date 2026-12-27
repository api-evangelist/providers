---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: PostPen Agentic Access
  operation_count: 16
  slug: postpen-ai-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://pdb.postpen.ai/functions/v1/agent-api
  baseurl_source: declared
  description: Does not change anything. Includes post statistics and growth insights from LinkedIn, X, Facebook, Instagram, Threads and YouTube, comments on LinkedIn company page posts, and the curated example post
  name: PostPen Read API
  slug: postpen-ai-read-api
- baseURL: https://pdb.postpen.ai/functions/v1/agent-api
  baseurl_source: declared
  description: Creates or changes posts. publish_now sends to every network in the post’s destinations.
  name: PostPen Write API
  slug: postpen-ai-write-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/postpen-ai/capabilities/postpen-ai-capability-edges.yml
  title: PostPen Business Capability Map
  type: CapabilityMap
  url: capabilities/postpen-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postpen-ai/agentic-access/postpen-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postpen-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postpen-ai/plans/postpen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postpen-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postpen-ai/rules/postpen-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/postpen-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/postpen-ai/json-ld/postpen-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postpen-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/postpen-ai/vocabulary/postpen-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postpen-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postpen-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postpen-ai/data-model/postpen-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postpen-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/postpen-ai/errors/postpen-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postpen-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postpen-ai/conformance/postpen-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postpen-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postpen-ai/llms/postpen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postpen-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/postpen-ai/well-known/postpen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postpen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/postpen-ai/hosts/postpen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postpen-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/postpen-ai/vendors/postpen-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postpen-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postpen.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://postpen.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postpen.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://postpen.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://postpen.ai/blog
- group: auth
  href: https://artifacts.apis.io/postpen-ai/authentication/postpen-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postpen-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postpen-ai/security/postpen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postpen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postpen.ai/
created: '2026-11-21'
description: PostPen provides AI‑driven social media scheduling, allowing agents to compose posts and automatically publish them to platforms such as LinkedIn, X, Facebook, Instagram, Threads, and YouTube. The service operates over the MCP framework with integrations for Grok Bot, Claude, ChatGPT, Muse, and Cursor, offering free, personal, and organization plans.
image: https://postpen.ai/brand/postpen-wordmark.png
jsonld:
- class_count: 1
  name: Postpen Ai Context
  property_count: 2
  slug: postpen-ai-context
layout: provider
modified: '2026-11-21'
name: PostPen
nav: Providers
network: true
overview: 'PostPen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Read API and Write API. Tagged areas include Social Media, Artificial Intelligence, Scheduling, Automation, and Marketing.


  The PostPen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostPen''s developer surface includes support, pricing, engineering blog, authentication, and 18 more developer resources.'
plans:
- name: PostPen Plans Pricing
  plan_count: 4
  slug: postpen-ai-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: PostPen API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: postpen-ai-rules
score:
  band: developing
  composite: 41.1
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
    base: 41.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.05
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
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
security:
- kind: authentication
  name: PostPen Authentication
  slug: postpen-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PostPen Domain Security
  slug: postpen-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: postpen-ai-publish-now
  slug: postpen-ai-publish-now
  url: https://artifacts.apis.io/postpen-ai/skills/postpen-ai-publish-now.md
- name: postpen-ai-read-posts
  slug: postpen-ai-read-posts
  url: https://artifacts.apis.io/postpen-ai/skills/postpen-ai-read-posts.md
slug: postpen-ai
tags:
- Social Media
- Artificial Intelligence
- Scheduling
- Automation
- Marketing
website: https://postpen.ai/
---
