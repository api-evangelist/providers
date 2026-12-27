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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Visibly AI Agentic Access
  operation_count: 11
  slug: visibly-ai-com-agentic-access
  summary_line: 11 operations · 8 acting
api_count: 1
apis:
- description: The admin API from Visibly AI, for admin.
  name: Visibly AI Admin API
  slug: visibly-ai-com-admin-api
- description: The auth API from Visibly AI, for auth.
  name: Visibly AI Auth API
  slug: visibly-ai-com-auth-api
artifact_total: 15
asyncapis:
- description: ''
  name: Visibly Ai Com Webhooks
  slug: visibly-ai-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/visibly-ai-com/data-model/visibly-ai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/visibly-ai-com-data-model.yml
- group: operate
  title: ''
  type: Support
  url: https://help.visibly-ai.com/
- group: agent
  href: https://artifacts.apis.io/visibly-ai-com/agentic-access/visibly-ai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/visibly-ai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/visibly-ai-com/plans/visibly-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/visibly-ai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/visibly-ai-com/rules/visibly-ai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/visibly-ai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/visibly-ai-com/vocabulary/visibly-ai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/visibly-ai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/visibly-ai-com/asyncapi/visibly-ai-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/visibly-ai-com-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/visibly-ai-com/authentication/visibly-ai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/visibly-ai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/visibly-ai-com/errors/visibly-ai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/visibly-ai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/visibly-ai-com/conformance/visibly-ai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/visibly-ai-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/visibly-ai-com/hosts/visibly-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/visibly-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/visibly-ai-com/vendors/visibly-ai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/visibly-ai-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.visibly-ai.com/releases
- group: auth
  href: https://artifacts.apis.io/visibly-ai-com/security/visibly-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visibly-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visibly-ai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.visibly-ai.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.visibly-ai.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.visibly-ai.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.visibly-ai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.visibly-ai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.visibly-ai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.visibly-ai.com/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.visibly-ai.com/privacy
created: '2026-11-28'
description: Visibly AI provides SEO automation and market intelligence through a suite of AI‑driven agents that automate crawling, analysis, strategy, and content creation. The platform offers tools such as a Crawling Agent, SEO Analyst, Strategist, and Copywriter, delivering end‑to‑end SEO workflows for freelancers, agencies, and in‑house teams. It integrates Google Search Console and Analytics, supports API access for CMS integration, and emphasizes data security with TLS 1.3 and EU data residency. Visibly AI aims to reduce manual SEO effort by up to 80% while maintaining human expertise and brand voice.
image: https://www.visibly-ai.com/static/og-image-20260928.png
json_schemas:
- name: GetApiV1ArticlesResponse
  property_count: 4
  slug: visibly-ai-com-get-api-v1-articles-response
- name: PostApiV1ArticlesIdConfirmRequest
  property_count: 1
  slug: visibly-ai-com-post-api-v1-articles-id-confirm-request
- name: PostApiV1ArticlesIdConfirmResponse
  property_count: 3
  slug: visibly-ai-com-post-api-v1-articles-id-confirm-response
- name: PostSeoGuide2026Response
  property_count: 3
  slug: visibly-ai-com-post-seo-guide2026-response
- name: PostWebhooksVisiblyRequest
  property_count: 8
  slug: visibly-ai-com-post-webhooks-visibly-request
- name: PostWebhooksVisiblyResponse
  property_count: 1
  slug: visibly-ai-com-post-webhooks-visibly-response
jsonld:
- class_count: 7
  name: Visibly Ai Com Context
  property_count: 15
  slug: visibly-ai-com-context
layout: provider
modified: '2026-11-28'
name: Visibly AI
nav: Providers
network: true
overview: 'Visibly AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Admin API and Auth API. Tagged areas include SEO Automation, Market Intelligence, Content Creation, AI Tools, and Enterprise Security.


  The Visibly AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Visibly AI''s developer surface includes support, authentication, changelog, documentation, API reference, getting-started guide, engineering blog, and 16 more developer resources.'
plans:
- name: Visibly AI Plans Pricing
  plan_count: 3
  slug: visibly-ai-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Visibly AI API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: visibly-ai-com-rules
score:
  band: developing
  composite: 45.6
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
    base: 45.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.6
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 49.4
    developer_ergonomics: 55.8
    discoverability: 48.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 33.3
      derived: 1
      marker_coverage: 33.3
      total: 3
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
security:
- kind: authentication
  name: Visibly AI Authentication
  slug: visibly-ai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Visibly AI Domain Security
  slug: visibly-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visibly-ai-com
tags:
- SEO Automation
- Market Intelligence
- Content Creation
- AI Tools
- Enterprise Security
- Plugins
website: https://visibly-ai.com/
---
