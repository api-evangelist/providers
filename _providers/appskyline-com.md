---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 2
  name: AppSkyline Agentic Access
  operation_count: 35
  slug: appskyline-com-agentic-access
  summary_line: 35 operations · 19 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.appskyline.com
  baseurl_source: declared
  description: The Apps API from AppSkyline — 2 operation(s) for apps.
  name: AppSkyline Apps API
  slug: appskyline-com-apps-api
- baseURL: https://api.appskyline.com
  baseurl_source: declared
  description: The Batch API from AppSkyline — 1 operation(s) for batch.
  name: AppSkyline Batch API
  slug: appskyline-com-batch-api
- baseURL: https://api.appskyline.com
  baseurl_source: declared
  description: The Google Play Publishing API from AppSkyline — 13 operation(s) for google play publishing.
  name: AppSkyline Google Play Publishing API
  slug: appskyline-com-google-play-publishing-api
- baseURL: https://api.appskyline.com
  baseurl_source: declared
  description: The Keywords API from AppSkyline — 2 operation(s) for keywords.
  name: AppSkyline Keywords API
  slug: appskyline-com-keywords-api
- baseURL: https://api.appskyline.com
  baseurl_source: declared
  description: The Metadata API from AppSkyline — 1 operation(s) for metadata.
  name: AppSkyline Metadata API
  slug: appskyline-com-metadata-api
- baseURL: https://api.appskyline.com
  baseurl_source: declared
  description: The Review Status API from AppSkyline — 1 operation(s) for review status.
  name: AppSkyline Review Status API
  slug: appskyline-com-review-status-api
- baseURL: https://api.appskyline.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Sandbox API from AppSkyline — 3 operation(s) for sandbox.
  name: AppSkyline Sandbox API
  slug: appskyline-com-sandbox-api
- baseURL: https://api.appskyline.com
  baseurl_source: declared
  description: The Stats API from AppSkyline — 1 operation(s) for stats.
  name: AppSkyline Stats API
  slug: appskyline-com-stats-api
- baseURL: https://api.appskyline.com
  baseurl_source: declared
  description: The Webhook subscriptions API from AppSkyline — 2 operation(s) for webhook subscriptions.
  name: AppSkyline Webhook subscriptions API
  slug: appskyline-com-webhook-subscriptions-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/appskyline-com/capabilities/appskyline-com-capability-edges.yml
  title: AppSkyline Business Capability Map
  type: CapabilityMap
  url: capabilities/appskyline-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/appskyline-com/agentic-access/appskyline-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appskyline-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/appskyline-com/plans/appskyline-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appskyline-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/appskyline-com/rules/appskyline-com-rules.yml
  title: ''
  type: Spectral
  url: rules/appskyline-com-rules.yml
- group: design
  href: https://artifacts.apis.io/appskyline-com/json-ld/appskyline-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appskyline-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/appskyline-com/vocabulary/appskyline-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appskyline-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/appskyline-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/appskyline-com/data-model/appskyline-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appskyline-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/appskyline-com/conventions/appskyline-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/appskyline-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/appskyline-com/conventions/appskyline-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appskyline-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/appskyline-com/errors/appskyline-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appskyline-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appskyline-com/conformance/appskyline-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appskyline-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/appskyline-com/llms/appskyline-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appskyline-com-llms.txt
- group: other
  href: https://artifacts.apis.io/appskyline-com/a2a/appskyline-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/appskyline-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/appskyline-com/well-known/appskyline-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appskyline-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/appskyline-com/hosts/appskyline-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appskyline-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/appskyline-com/vendors/appskyline-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appskyline-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.appskyline.com/en/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.appskyline.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://api.appskyline.com/api/sandbox/keywords
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appskyline.com/en/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.appskyline.com/en/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appskyline
- group: docs
  title: ''
  type: Documentation
  url: https://www.appskyline.com/docs/en/
- group: company
  title: ''
  type: Blog
  url: https://www.appskyline.com/blog/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.appskyline.com</span
- group: docs
  title: ''
  type: APIReference
  url: https://www.appskyline.com/api/
- group: auth
  href: https://artifacts.apis.io/appskyline-com/authentication/appskyline-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appskyline-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/appskyline-com/security/appskyline-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appskyline-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appskyline.com/
- group: commercial
  href: https://artifacts.apis.io/appskyline-com/terms/appskyline-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appskyline-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appskyline-com/privacy/appskyline-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appskyline-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appskyline-com/eligibility/appskyline-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appskyline-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/appskyline-com/ai-preferences/appskyline-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/appskyline-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appskyline/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appskyline/claude-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://appskyline.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://appskyline.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.appskyline.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.appskyline.com/.well-known/skills/index.json
created: '2026-11-01'
description: AppSkyline is an App Store Optimization platform operated by Waiterio LLC. It helps app developers, ASO managers, and growth teams track keyword positions, inspect live store results, research competing apps, and evaluate listing metadata across the iOS App Store, Mac App Store, Google Play, and Microsoft Store. The service offers a web dashboard, native applications, a REST API, a public CLI, reusable Agent Skills, and an OAuth‑protected MCP server for integration with Claude and ChatGPT.
finops:
- has_sources: true
  method: derived
  name: AppSkyline Finops
  primary_unit: ''
  service_category: ''
  slug: appskyline-com-finops
  template: true
image: https://www.imagelato.com/images/og-appskyline-en-b0afa624.jpg
json_schemas:
- name: App
  property_count: 6
  slug: appskyline-com-app
- name: BatchResponse
  property_count: 0
  slug: appskyline-com-batch-response
- name: EngagementRow
  property_count: 5
  slug: appskyline-com-engagement-row
- name: KeywordPage
  property_count: 2
  slug: appskyline-com-keyword-page
- name: Keyword
  property_count: 7
  slug: appskyline-com-keyword
- name: WebhookSubscription
  property_count: 6
  slug: appskyline-com-webhook-subscription
jsonld:
- class_count: 8
  name: Appskyline Com Context
  property_count: 24
  slug: appskyline-com-context
layout: provider
modified: '2026-11-01'
name: AppSkyline
nav: Providers
network: true
overview: 'AppSkyline publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Apps API, Batch API, Google Play Publishing API, and 6 more. Tagged areas include App Store Optimization, Analytics, Marketing, Software-as-a-Service, and Developer Tools.


  The AppSkyline catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AppSkyline''s developer surface includes sandbox, pricing, documentation, engineering blog, API reference, authentication, and 34 more developer resources.'
plans:
- name: AppSkyline Plans Pricing
  plan_count: 1
  slug: appskyline-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: AppSkyline API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 7
  slug: appskyline-com-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.74
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 48.1
    discoverability: 83.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appskyline-com/appskyline-com-2026-12-08T192651.png
security:
- kind: authentication
  name: AppSkyline Authentication
  slug: appskyline-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AppSkyline Domain Security
  slug: appskyline-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: appskyline-com
tags:
- App Store Optimization
- Analytics
- Marketing
- Software-as-a-Service
- Developer Tools
- Company
website: https://appskyline.com/
---
