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
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: zvid-io Agentic Access
  operation_count: 52
  slug: zvid-io-agentic-access
  summary_line: 52 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: API key management operations
  name: zvid-io API Keys API
  slug: zvid-io-api-keys-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: Free creative planning and project-authoring helpers
  name: zvid-io Authoring API
  slug: zvid-io-authoring-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: One template + many variable sets in a single request
  name: zvid-io Bulk Render API
  slug: zvid-io-bulk-render-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: Credit balance and transaction management
  name: zvid-io Credits API
  slug: zvid-io-credits-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: Designed examples and reusable creative assets
  name: zvid-io Library API
  slug: zvid-io-library-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: Editor draft projects (open them in the visual editor)
  name: zvid-io Projects API
  slug: zvid-io-projects-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: Video and image rendering operations
  name: zvid-io Render API
  slug: zvid-io-render-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  conformant_ops: 1
  description: Zvid's stock library
  name: zvid-io Stock API
  slug: zvid-io-stock-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: Stored, variable-driven project templates
  name: zvid-io Templates API
  slug: zvid-io-templates-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: Your hosted media library
  name: zvid-io Uploads API
  slug: zvid-io-uploads-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: User profile operations
  name: zvid-io User API
  slug: zvid-io-user-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: HMAC-signed render event deliveries
  name: zvid-io Webhooks API
  slug: zvid-io-webhooks-api
- baseURL: https://api.zvid.io
  baseurl_source: declared
  description: The Zvid API API from zvid-io — 0 operation(s) for zvid api.
  name: zvid-io Zvid API
  slug: zvid-io-zvid-api-api
artifact_total: 47
asyncapis:
- description: ''
  name: Zvid Io Webhooks
  slug: zvid-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/zvid-io/capabilities/zvid-io-capability-edges.yml
  title: zvid-io Business Capability Map
  type: CapabilityMap
  url: capabilities/zvid-io-capability-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zvid.io/docs/endpoints/zvid-api/
- group: agent
  href: https://artifacts.apis.io/zvid-io/agentic-access/zvid-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zvid-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zvid-io/plans/zvid-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zvid-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zvid-io/rules/zvid-io-rules.yml
  title: ''
  type: Spectral
  url: rules/zvid-io-rules.yml
- group: design
  href: https://artifacts.apis.io/zvid-io/json-ld/zvid-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zvid-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/zvid-io/vocabulary/zvid-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zvid-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zvid-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zvid-io/asyncapi/zvid-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zvid-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zvid-io/data-model/zvid-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zvid-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/zvid-io/authentication/zvid-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zvid-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/zvid-io/errors/zvid-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zvid-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zvid-io/conformance/zvid-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zvid-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zvid-io/llms/zvid-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zvid-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/zvid-io/well-known/zvid-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zvid-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/zvid-io/hosts/zvid-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zvid-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/zvid-io/vendors/zvid-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zvid-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://zvid.io/features/webhooks
- group: build
  title: ''
  type: SDKs
  url: https://zvid.io/features/sdks
- group: company
  title: ''
  type: Newsroom
  url: https://zvid.io/templates/category/news
- group: start
  title: ''
  type: Login
  url: https://app.zvid.io/login
- group: auth
  href: https://artifacts.apis.io/zvid-io/security/zvid-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zvid-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zvid.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://editor.zvid.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zvid.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zvid.io/docs/quick-start/
- group: operate
  title: ''
  type: Support
  url: https://zvid.io/contact
- group: company
  title: ''
  type: Blog
  url: https://zvid.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zvid-io
- group: commercial
  title: ''
  type: Pricing
  url: https://zvid.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zvid.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zvid.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/zvid-io/workspace
- group: commercial
  href: https://artifacts.apis.io/zvid-io/terms/zvid-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zvid-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zvid-io/privacy/zvid-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zvid-io-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/zvid-io/ai-preferences/zvid-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zvid-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zvid-io/data-license/zvid-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zvid-io-data-license.yml
created: '2026-10-31'
description: Zvid provides a video generation platform that lets developers create videos and images programmatically via a JSON‑based API. Users can design templates visually in a web editor, then render personalized videos at scale, with support for bulk rendering, webhooks, and credit‑based pricing. The service offers a free tier with monthly credits and paid plans for higher volume, and includes extensive documentation, SDKs, and integration guides.
finops:
- has_sources: true
  method: derived
  name: zvid-io Finops
  primary_unit: ''
  service_category: ''
  slug: zvid-io-finops
  template: true
image: https://zvid.io/logo.png
json_schemas:
- name: ApiKeyCreated
  property_count: 5
  slug: zvid-io-api-key-created
- name: ApiKeyList
  property_count: 1
  slug: zvid-io-api-key-list
- name: ApiKeyStats
  property_count: 3
  slug: zvid-io-api-key-stats
- name: BulkRenderAccepted
  property_count: 10
  slug: zvid-io-bulk-render-accepted
- name: CreativePlanRequest
  property_count: 11
  slug: zvid-io-creative-plan-request
- name: CreditBalance
  property_count: 3
  slug: zvid-io-credit-balance
- name: LibraryItem
  property_count: 12
  slug: zvid-io-library-item
- name: LibraryList
  property_count: 6
  slug: zvid-io-library-list
- name: RenderJobRequest
  property_count: 6
  slug: zvid-io-render-job-request
- name: RenderJobStatus
  property_count: 9
  slug: zvid-io-render-job-status
- name: Zvid authoring project and template input
  property_count: 19
  slug: zvid-io-render-payload
- name: StockSearchResult
  property_count: 7
  slug: zvid-io-stock-search-result
- name: TransactionList
  property_count: 2
  slug: zvid-io-transaction-list
- name: UploadList
  property_count: 2
  slug: zvid-io-upload-list
- name: Upload
  property_count: 10
  slug: zvid-io-upload
- name: UsageStats
  property_count: 5
  slug: zvid-io-usage-stats
- name: UserProfile
  property_count: 3
  slug: zvid-io-user-profile
- name: WebhookDelivery
  property_count: 10
  slug: zvid-io-webhook-delivery
- name: WebhookList
  property_count: 2
  slug: zvid-io-webhook-list
- name: WebhookRequest
  property_count: 3
  slug: zvid-io-webhook-request
- name: Webhook
  property_count: 12
  slug: zvid-io-webhook
- name: WebhookUpdate
  property_count: 4
  slug: zvid-io-webhook-update
jsonld:
- class_count: 94
  name: Zvid Io Context
  property_count: 266
  slug: zvid-io-context
layout: provider
modified: '2026-10-31'
name: zvid-io
nav: Providers
network: true
overview: 'zvid-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including API Keys API, Authoring API, Bulk Render API, and 10 more. Tagged areas include Company, Video, Automation, and Media.


  The zvid-io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  zvid-io''s developer surface includes API reference, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: zvid-io Plans Pricing
  plan_count: 5
  slug: zvid-io-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: zvid-io API Rules
  rule_count: 18
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 4
  slug: zvid-io-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 59.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.07
  coverage:
    artifact_dirs: 34
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 66.9
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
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
    score: 38.9
security:
- kind: authentication
  name: zvid-io Authentication
  slug: zvid-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: zvid-io Domain Security
  slug: zvid-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: zvid-io-create-and-preview-template
  slug: zvid-io-create-and-preview-template
  url: https://artifacts.apis.io/zvid-io/skills/zvid-io-create-and-preview-template.md
- name: zvid-io-create-and-test-webhook
  slug: zvid-io-create-and-test-webhook
  url: https://artifacts.apis.io/zvid-io/skills/zvid-io-create-and-test-webhook.md
- name: zvid-io-project-lifecycle
  slug: zvid-io-project-lifecycle
  url: https://artifacts.apis.io/zvid-io/skills/zvid-io-project-lifecycle.md
- name: zvid-io-upload-file
  slug: zvid-io-upload-file
  url: https://artifacts.apis.io/zvid-io/skills/zvid-io-upload-file.md
slug: zvid-io
tags:
- Company
- Video
- Automation
- Media
website: https://zvid.io/
---
