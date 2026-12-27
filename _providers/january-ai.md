---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: January AI Agentic Access
  operation_count: 31
  slug: january-ai-agentic-access
  summary_line: 31 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: 'Two credentials reach this API: your API key (`sk-…`) for calls from your own servers, and a client token (`ct-…`) for calls from a mobile app. Mint a client token here from your API key — on your bac'
  name: January AI Authentication API
  slug: january-ai-authentication-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: Your credit allowance for the current billing period and what you have spent of it.
  name: January AI Credits API
  slug: january-ai-credits-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: The extractions API from January AI, for extractions.
  name: January AI Extractions API
  slug: january-ai-extractions-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: 'Food recognition, three ways: interpret food into structured data from a photo (a meal or a packaged food’s label) or a plain-English description, and correct the result conversationally. Every analys'
  name: January AI Food Analysis API
  slug: january-ai-food-analysis-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: Create and query an end user's food diary.
  name: January AI Food Logs API
  slug: january-ai-food-logs-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: Search the food database by name or barcode, and get healthier alternatives for any food.
  name: January AI Foods API
  slug: january-ai-foods-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: Glucose intelligence for a meal — a predicted curve and an impact score in one call, no sensor required. CGM personalization rides the same endpoint via cgm_data.
  name: January AI Glucose API
  slug: january-ai-glucose-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: The literature API from January AI, for literature.
  name: January AI Literature API
  slug: january-ai-literature-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: The patients API from January AI, for patients.
  name: January AI Patients API
  slug: january-ai-patients-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: Find restaurants and menu items near a location.
  name: January AI Restaurants API
  slug: january-ai-restaurants-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: Record an end user's water intake and read it back as daily totals.
  name: January AI Water Logs API
  slug: january-ai-water-logs-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: Record an end user's weight and read it back as one value per day.
  name: January AI Weight Logs API
  slug: january-ai-weight-logs-api
- baseURL: https://partners.january.ai
  baseurl_source: declared
  description: The Chat Completions API from January AI, for chat completions.
  name: January AI Chat Completions API
  slug: january-ai-chat-completions-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/january-ai/agentic-access/january-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/january-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/january-ai/rules/january-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/january-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/january-ai/json-ld/january-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/january-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/january-ai/vocabulary/january-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/january-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/january-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/january-ai/data-model/january-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/january-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/january-ai/conventions/january-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/january-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/january-ai/conventions/january-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/january-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/january-ai/errors/january-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/january-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/january-ai/conformance/january-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/january-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/january-ai/llms/january-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/january-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/january-ai/mcp/january-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/january-ai-mcp.yml
- group: operate
  title: ''
  type: Support
  url: https://support.january.ai/support/home
- group: company
  title: ''
  type: Newsroom
  url: https://january.ai/press
- group: start
  title: ''
  type: Login
  url: https://dashboard.january.ai/sign-in
- group: company
  title: ''
  type: Blog
  url: https://blog.january.ai/
- group: auth
  href: https://artifacts.apis.io/january-ai/authentication/january-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/january-ai-authentication.yml
- group: other
  href: https://artifacts.apis.io/january-ai/hosts/january-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/january-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/january-ai/vendors/january-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/january-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/january-ai/security/january-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/january-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://january.ai
- group: docs
  title: ''
  type: Documentation
  url: https://january.ai/apis
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://january.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://january.ai/terms-of-use
- group: start
  title: ''
  type: DeveloperPortal
  url: https://january.ai/developer-terms
created: '2026-12-04'
description: January AI provides a health intelligence infrastructure platform that aggregates fragmented health data, applies AI-driven analysis, and delivers personalized health insights via APIs and clinician tools. The company offers capabilities such as metabolic and nutrition intelligence, longitudinal health context, and integration of clinical records, diagnostics, wearables, and multi‑omics data. Backed by peer‑reviewed research and qualified by Mayo Clinic, the platform is SOC 2 Type 2 and HIPAA compliant, serving over 650 digital health companies, health systems, and care providers.
image: https://january.ai/og/home.jpg
json_schemas:
- name: ClientToken
  property_count: 5
  slug: january-ai-client-token
- name: CorrectFoodAnalysisRequest
  property_count: 3
  slug: january-ai-correct-food-analysis-request
- name: CreditBalance
  property_count: 7
  slug: january-ai-credit-balance
- name: FoodLogSummary
  property_count: 8
  slug: january-ai-food-log-summary
- name: Food
  property_count: 10
  slug: january-ai-food
- name: ImageFoodAnalysisRequest
  property_count: 4
  slug: january-ai-image-food-analysis-request
jsonld:
- class_count: 106
  name: January Ai Context
  property_count: 274
  slug: january-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at support.january.ai.
  name: January AI MCP Server
  slug: january-ai-mcp-yml
modified: '2026-12-04'
name: January AI
nav: Providers
network: true
overview: 'January AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Authentication API, Credits API, Extractions API, and 10 more. Tagged areas include Company, Health, Artificial Intelligence, and Data.


  The January AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  January AI''s developer surface includes support, engineering blog, authentication, documentation, and 21 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: January AI API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 7
  slug: january-ai-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 12.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.37
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 40.5
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 39.0
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/january-ai/january-ai-2026-12-08T221605.png
security:
- kind: authentication
  name: January AI Authentication
  slug: january-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: January AI Domain Security
  slug: january-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: january-ai-create-and-fetch-extraction
  slug: january-ai-create-and-fetch-extraction
  url: https://artifacts.apis.io/january-ai/skills/january-ai-create-and-fetch-extraction.md
- name: january-ai-find-food
  slug: january-ai-find-food
  url: https://artifacts.apis.io/january-ai/skills/january-ai-find-food.md
- name: january-ai-log-foods
  slug: january-ai-log-foods
  url: https://artifacts.apis.io/january-ai/skills/january-ai-log-foods.md
- name: january-ai-water-logs
  slug: january-ai-water-logs
  url: https://artifacts.apis.io/january-ai/skills/january-ai-water-logs.md
- name: january-ai-weight-logs
  slug: january-ai-weight-logs
  url: https://artifacts.apis.io/january-ai/skills/january-ai-weight-logs.md
slug: january-ai
tags:
- Company
- Health
- Artificial Intelligence
- Data
website: https://january.ai
---
