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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: BeYourCover Agentic Access
  operation_count: 34
  slug: beyourcover-com-agentic-access
  summary_line: 34 operations · 19 acting
api_count: 1
apis:
- baseURL: https://beyourcover.com
  baseurl_source: declared
  description: Subscription credits and API capability discovery.
  name: BeYourCover Account API
  slug: beyourcover-com-account-api
- baseURL: https://beyourcover.com
  baseurl_source: declared
  description: The Books API from BeYourCover — 3 operation(s) for books.
  name: BeYourCover Books API
  slug: beyourcover-com-books-api
- baseURL: https://beyourcover.com
  baseurl_source: declared
  description: Agency client workspaces, as in the app's client panel.
  name: BeYourCover Clients API
  slug: beyourcover-com-clients-api
- baseURL: https://beyourcover.com
  baseurl_source: declared
  description: The Covers API from BeYourCover — 14 operation(s) for covers.
  name: BeYourCover Covers API
  slug: beyourcover-com-covers-api
- baseURL: https://beyourcover.com
  baseurl_source: declared
  description: The Jobs API from BeYourCover — 2 operation(s) for jobs.
  name: BeYourCover Jobs API
  slug: beyourcover-com-jobs-api
- baseURL: https://beyourcover.com
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated service discovery and health. Linked from the RFC 9727 API catalog at `/.well-known/api-catalog`.
  name: BeYourCover Service API
  slug: beyourcover-com-service-api
- baseURL: https://beyourcover.com
  baseurl_source: declared
  description: The Templates API from BeYourCover — 1 operation(s) for templates.
  name: BeYourCover Templates API
  slug: beyourcover-com-templates-api
- baseURL: https://beyourcover.com
  baseurl_source: declared
  description: Full print wrap covers (back + spine + front). New wraps are Amazon KDP; a Barnes & Noble design made in the browser wrap editor can be listed, read and re-rendered.
  name: BeYourCover Wraps API
  slug: beyourcover-com-wraps-api
artifact_total: 45
asyncapis:
- description: ''
  name: Beyourcover Com Webhooks
  slug: beyourcover-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/beyourcover-com/capabilities/beyourcover-com-capability-edges.yml
  title: BeYourCover Business Capability Map
  type: CapabilityMap
  url: capabilities/beyourcover-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/beyourcover-com/plans/beyourcover-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beyourcover-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/beyourcover-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beyourcover-com/data-model/beyourcover-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beyourcover-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/beyourcover-com/authentication/beyourcover-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beyourcover-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/beyourcover-com/errors/beyourcover-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beyourcover-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/beyourcover-com/llms/beyourcover-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beyourcover-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/beyourcover-com/well-known/beyourcover-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beyourcover-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/beyourcover-com/hosts/beyourcover-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beyourcover-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/beyourcover-com/vendors/beyourcover-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beyourcover-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beyourcover.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beyourcover.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://beyourcover.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://beyourcover.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/beyourcover-com/security/beyourcover-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyourcover-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beyourcover.com/
- group: docs
  title: ''
  type: Documentation
  url: https://beyourcover.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://beyourcover.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://beyourcover.com/#pricing
- group: commercial
  href: https://artifacts.apis.io/beyourcover-com/terms/beyourcover-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beyourcover-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beyourcover-com/privacy/beyourcover-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beyourcover-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beyourcover-com/eligibility/beyourcover-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beyourcover-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beyourcover-com/ai-preferences/beyourcover-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beyourcover-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beyourcover-com/data-license/beyourcover-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beyourcover-com-data-license.yml
created: '2026-11-02'
description: BeYourCover is an AI-powered book cover generator designed for authors and publishers. It creates professional, genre‑perfect covers in seconds using smart AI analysis of your book information, simplifying the publishing process and helping you captivate readers with tailored designs.
image: https://beyourcover.com/opengraph-image.png?opengraph-image.2jt8t_upppv6e.png
json_schemas:
- name: BookClientAssigned
  property_count: 2
  slug: beyourcover-com-book-client-assigned
- name: BookClientAssignment
  property_count: 1
  slug: beyourcover-com-book-client-assignment
- name: BookCreated
  property_count: 4
  slug: beyourcover-com-book-created
- name: BookList
  property_count: 2
  slug: beyourcover-com-book-list
- name: BookMotifList
  property_count: 3
  slug: beyourcover-com-book-motif-list
- name: BookSummary
  property_count: 17
  slug: beyourcover-com-book-summary
- name: BookUpdate
  property_count: 9
  slug: beyourcover-com-book-update
- name: Capabilities
  property_count: 6
  slug: beyourcover-com-capabilities
- name: ClientCreate
  property_count: 2
  slug: beyourcover-com-client-create
- name: ClientList
  property_count: 1
  slug: beyourcover-com-client-list
- name: Client
  property_count: 7
  slug: beyourcover-com-client
- name: CoverDetail
  property_count: 5
  slug: beyourcover-com-cover-detail
- name: CoverImported
  property_count: 9
  slug: beyourcover-com-cover-imported
- name: CoverOperationJobQueued
  property_count: 8
  slug: beyourcover-com-cover-operation-job-queued
- name: CreditSummary
  property_count: 9
  slug: beyourcover-com-credit-summary
- name: GenerateJobQueued
  property_count: 5
  slug: beyourcover-com-generate-job-queued
- name: Health
  property_count: 3
  slug: beyourcover-com-health
- name: JobList
  property_count: 2
  slug: beyourcover-com-job-list
- name: JobReplay
  property_count: 8
  slug: beyourcover-com-job-replay
- name: Job
  property_count: 12
  slug: beyourcover-com-job
- name: TemplateList
  property_count: 2
  slug: beyourcover-com-template-list
- name: UploadTicket
  property_count: 7
  slug: beyourcover-com-upload-ticket
- name: WrapDetail
  property_count: 20
  slug: beyourcover-com-wrap-detail
- name: WrapDimensions
  property_count: 13
  slug: beyourcover-com-wrap-dimensions
- name: WrapExtendJobQueued
  property_count: 7
  slug: beyourcover-com-wrap-extend-job-queued
- name: WrapJobQueued
  property_count: 8
  slug: beyourcover-com-wrap-job-queued
- name: WrapRenderResult
  property_count: 6
  slug: beyourcover-com-wrap-render-result
jsonld:
- class_count: 50
  name: Beyourcover Com Context
  property_count: 149
  slug: beyourcover-com-context
layout: provider
modified: '2026-11-02'
name: BeYourCover
nav: Providers
network: true
overview: 'BeYourCover publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Books API, Clients API, and 5 more. Tagged areas include Company, Artificial Intelligence, Book Cover, Design, and Publishing.


  The BeYourCover catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BeYourCover''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: BeYourCover Plans Pricing
  plan_count: 1
  slug: beyourcover-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: BeYourCover API Rules
  rule_count: 64
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 8
  slug: beyourcover-com-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.64
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.5
    catalog_earned_first_party: 8.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 66.4
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BeYourCover Authentication
  slug: beyourcover-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BeYourCover Domain Security
  slug: beyourcover-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: beyourcover-com-create-and-render-wrap
  slug: beyourcover-com-create-and-render-wrap
  url: https://artifacts.apis.io/beyourcover-com/skills/beyourcover-com-create-and-render-wrap.md
- name: beyourcover-com-generate-and-retrieve-cover
  slug: beyourcover-com-generate-and-retrieve-cover
  url: https://artifacts.apis.io/beyourcover-com/skills/beyourcover-com-generate-and-retrieve-cover.md
- name: beyourcover-com-manage-client-books
  slug: beyourcover-com-manage-client-books
  url: https://artifacts.apis.io/beyourcover-com/skills/beyourcover-com-manage-client-books.md
slug: beyourcover-com
tags:
- Company
- Artificial Intelligence
- Book Cover
- Design
- Publishing
website: https://beyourcover.com/
---
