---
access_model:
  confidence: medium
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 245
  human_in_the_loop: 2
  name: PostKing Agentic Access
  operation_count: 382
  slug: postking-app-agentic-access
  summary_line: 382 operations · 245 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://try.postking.app
  baseurl_source: declared
  description: The Agent API from PostKing — 286 operation(s) for agent.
  name: PostKing Agent API
  slug: postking-app-agent-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/postking-app/capabilities/postking-app-capability-edges.yml
  title: PostKing Business Capability Map
  type: CapabilityMap
  url: capabilities/postking-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postking-app/agentic-access/postking-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postking-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postking-app/plans/postking-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postking-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postking-app/rules/postking-app-rules.yml
  title: ''
  type: Spectral
  url: rules/postking-app-rules.yml
- group: design
  href: https://artifacts.apis.io/postking-app/json-ld/postking-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postking-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/postking-app/vocabulary/postking-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postking-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postking-app/data-model/postking-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postking-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/postking-app/cli/postking-app-cli.yml
  title: ''
  type: CLI
  url: cli/postking-app-cli.yml
- group: design
  href: https://artifacts.apis.io/postking-app/conventions/postking-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postking-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/postking-app/conventions/postking-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postking-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postking-app/authentication/postking-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postking-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/postking-app/errors/postking-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postking-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postking-app/conformance/postking-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postking-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postking-app/llms/postking-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postking-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/postking-app/well-known/postking-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postking-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/postking-app/hosts/postking-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postking-app-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://try.postking.app/auth/register
- group: commercial
  title: ''
  type: Pricing
  url: https://postking.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://postking.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.postking.app/getting-started/connect-social-accounts
- group: docs
  title: ''
  type: Documentation
  url: https://docs.postking.app/
- group: auth
  href: https://artifacts.apis.io/postking-app/security/postking-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postking-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postking.app/
created: '2026-11-21'
description: PostKing provides AI‑powered SEO, content creation and social media automation for brands. Its platform generates multilingual blog posts, landing pages and social updates, helping businesses increase impressions and traffic across search engines and AI assistants. The service offers a free trial, demo bookings and tiered pricing for small businesses to enterprises.
image: https://try.postking.app/og-images/postking-landing-mgs2s29t.png
json_schemas:
- name: BlogPatchBody
  property_count: 22
  slug: postking-app-blog-patch-body
- name: GeoSiteAuditResponse
  property_count: 3
  slug: postking-app-geo-site-audit-response
- name: RedditPerformanceResponse
  property_count: 11
  slug: postking-app-reddit-performance-response
- name: SocialPerformanceResponse
  property_count: 15
  slug: postking-app-social-performance-response
- name: ToolCreateBody
  property_count: 24
  slug: postking-app-tool-create-body
- name: ToolUpdateBody
  property_count: 25
  slug: postking-app-tool-update-body
jsonld:
- class_count: 120
  name: Postking App Context
  property_count: 268
  slug: postking-app-context
layout: provider
modified: '2026-11-21'
name: PostKing
nav: Providers
network: true
overview: 'PostKing publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include SEO, Content Automation, Social Media, Artificial Intelligence, and Marketing.


  The PostKing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostKing''s developer surface includes CLI, authentication, signup flow, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: PostKing Plans Pricing
  plan_count: 5
  slug: postking-app-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: PostKing API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 6
  slug: postking-app-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 44.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.57
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: PostKing Authentication
  slug: postking-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PostKing Domain Security
  slug: postking-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: postking-app
tags:
- SEO
- Content Automation
- Social Media
- Artificial Intelligence
- Marketing
website: https://postking.app/
---
