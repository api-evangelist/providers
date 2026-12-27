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
    agent_skills: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Simplo Agentic Access
  operation_count: 20
  slug: getsimplo-ai-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.getsimplo.ai/v1
  baseurl_source: declared
  description: The Credits API from Simplo — 1 operation(s) for credits.
  name: Simplo Credits API
  slug: getsimplo-ai-credits-api
- baseURL: https://api.getsimplo.ai/v1
  baseurl_source: declared
  description: The Generate API from Simplo — 3 operation(s) for generate.
  name: Simplo Generate API
  slug: getsimplo-ai-generate-api
- baseURL: https://api.getsimplo.ai/v1
  baseurl_source: declared
  description: The Openapi.json API from Simplo — 1 operation(s) for openapi.json.
  name: Simplo Openapi.json API
  slug: getsimplo-ai-openapi-json-api
- baseURL: https://api.getsimplo.ai/v1
  baseurl_source: declared
  description: The Posts API from Simplo — 4 operation(s) for posts.
  name: Simplo Posts API
  slug: getsimplo-ai-posts-api
- baseURL: https://api.getsimplo.ai/v1
  baseurl_source: declared
  description: The Projects API from Simplo — 5 operation(s) for projects.
  name: Simplo Projects API
  slug: getsimplo-ai-projects-api
- baseURL: https://api.getsimplo.ai/v1
  baseurl_source: declared
  description: The Uploads API from Simplo — 2 operation(s) for uploads.
  name: Simplo Uploads API
  slug: getsimplo-ai-uploads-api
- baseURL: https://api.getsimplo.ai/v1
  baseurl_source: declared
  description: The Videos API from Simplo — 1 operation(s) for videos.
  name: Simplo Videos API
  slug: getsimplo-ai-videos-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/getsimplo-ai/capabilities/getsimplo-ai-capability-edges.yml
  title: Simplo Business Capability Map
  type: CapabilityMap
  url: capabilities/getsimplo-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getsimplo-ai/agentic-access/getsimplo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getsimplo-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getsimplo-ai/plans/getsimplo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getsimplo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getsimplo-ai/rules/getsimplo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/getsimplo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/getsimplo-ai/json-ld/getsimplo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getsimplo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/getsimplo-ai/vocabulary/getsimplo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getsimplo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getsimplo-ai/data-model/getsimplo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getsimplo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/getsimplo-ai/conventions/getsimplo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getsimplo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/getsimplo-ai/conventions/getsimplo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getsimplo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/getsimplo-ai/errors/getsimplo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getsimplo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getsimplo-ai/conformance/getsimplo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsimplo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsimplo-ai/llms/getsimplo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsimplo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getsimplo-ai/well-known/getsimplo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsimplo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsimplo-ai/hosts/getsimplo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsimplo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsimplo-ai/vendors/getsimplo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsimplo-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getsimplo-ai/authentication/getsimplo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getsimplo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getsimplo-ai/security/getsimplo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsimplo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsimplo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://getsimplo.ai/#product
- group: docs
  title: ''
  type: APIReference
  url: https://getsimplo.ai/mcp/
- group: start
  title: ''
  type: GettingStarted
  url: https://getsimplo.ai/#how
- group: commercial
  title: ''
  type: Pricing
  url: https://getsimplo.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getsimplo.ai/login?lang=en&mode=register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsimplo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsimplo.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://getsimplo.ai/blog
created: '2026-11-10'
description: Simplo provides an AI‑powered social media posting service for small business owners and founders. It learns a business’s voice from its website, writes weekly posts, and schedules them across Instagram, Facebook, X, TikTok and YouTube after owner approval. The platform offers a three‑day free trial with no credit‑card required, aiming to automate consistent content creation and boost online presence.
image: https://getsimplo.ai/og/en.jpg
jsonld:
- class_count: 1
  name: Getsimplo Ai Context
  property_count: 1
  slug: getsimplo-ai-context
layout: provider
modified: '2026-11-10'
name: Simplo
nav: Providers
network: true
overview: 'Simplo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Credits API, Generate API, Openapi.json API, and 4 more. Tagged areas include Company, Artificial Intelligence, Social Media, Automation, and Small Business.


  The Simplo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Simplo''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 19 more developer resources.'
plans:
- name: Simplo Plans Pricing
  plan_count: 2
  slug: getsimplo-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Simplo API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 8
  slug: getsimplo-ai-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.62
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getsimplo-ai/getsimplo-ai-2026-12-08T212210.png
security:
- kind: authentication
  name: Simplo Authentication
  slug: getsimplo-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Simplo Domain Security
  slug: getsimplo-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getsimplo-ai
tags:
- Company
- Artificial Intelligence
- Social Media
- Automation
- Small Business
website: https://getsimplo.ai/
---
