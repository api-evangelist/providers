---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    consent_identity: false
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
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: AskCrawl Agentic Access
  operation_count: 45
  slug: askcrawl-agentic-access
  summary_line: 45 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The account API from AskCrawl, for account.
  name: AskCrawl Account API
  slug: askcrawl-account-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The answers API from AskCrawl, for answers.
  name: AskCrawl Answers API
  slug: askcrawl-answers-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The catalog API from AskCrawl, for catalog.
  name: AskCrawl Catalog API
  slug: askcrawl-catalog-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The jobs API from AskCrawl, for jobs.
  name: AskCrawl Jobs API
  slug: askcrawl-jobs-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The posts API from AskCrawl, for posts.
  name: AskCrawl Posts API
  slug: askcrawl-posts-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The products API from AskCrawl, for products.
  name: AskCrawl Products API
  slug: askcrawl-products-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The questions API from AskCrawl, for questions.
  name: AskCrawl Questions API
  slug: askcrawl-questions-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The reports API from AskCrawl, for reports.
  name: AskCrawl Reports API
  slug: askcrawl-reports-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The serp API from AskCrawl, for serp.
  name: AskCrawl Serp API
  slug: askcrawl-serp-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The sites API from AskCrawl, for sites.
  name: AskCrawl Sites API
  slug: askcrawl-sites-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The status API from AskCrawl, for status.
  name: AskCrawl Status API
  slug: askcrawl-status-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The web API from AskCrawl, for web.
  name: AskCrawl Web API
  slug: askcrawl-web-api
- baseURL: https://api.askcrawl.com
  baseurl_source: declared
  description: The webhooks API from AskCrawl, for webhooks.
  name: AskCrawl Webhooks API
  slug: askcrawl-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Askcrawl Webhooks
  slug: askcrawl-webhooks
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.askcrawl.com/docs/quickstart
- group: agent
  href: https://artifacts.apis.io/askcrawl/agentic-access/askcrawl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/askcrawl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/askcrawl/plans/askcrawl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askcrawl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/askcrawl/rules/askcrawl-rules.yml
  title: ''
  type: Spectral
  url: rules/askcrawl-rules.yml
- group: design
  href: https://artifacts.apis.io/askcrawl/json-ld/askcrawl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/askcrawl-context.jsonld
- group: design
  href: https://artifacts.apis.io/askcrawl/vocabulary/askcrawl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/askcrawl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/askcrawl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/askcrawl/asyncapi/askcrawl-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/askcrawl-webhooks.yml
- group: design
  href: https://artifacts.apis.io/askcrawl/data-model/askcrawl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/askcrawl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/askcrawl/changelog/askcrawl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/askcrawl-changelog.yml
- group: design
  href: https://artifacts.apis.io/askcrawl/conventions/askcrawl-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/askcrawl-conventions.yml
- group: design
  href: https://artifacts.apis.io/askcrawl/conventions/askcrawl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/askcrawl-conventions.yml
- group: auth
  href: https://artifacts.apis.io/askcrawl/authentication/askcrawl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/askcrawl-authentication.yml
- group: design
  href: https://artifacts.apis.io/askcrawl/errors/askcrawl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/askcrawl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/askcrawl/conformance/askcrawl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/askcrawl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/askcrawl/llms/askcrawl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askcrawl-llms.txt
- group: auth
  href: https://artifacts.apis.io/askcrawl/well-known/askcrawl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/askcrawl-security.txt
- group: agent
  href: https://artifacts.apis.io/askcrawl/well-known/askcrawl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askcrawl-well-known.yml
- group: other
  href: https://artifacts.apis.io/askcrawl/hosts/askcrawl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askcrawl-hosts.yml
- group: other
  href: https://artifacts.apis.io/askcrawl/vendors/askcrawl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askcrawl-vendors.yml
- group: build
  href: https://artifacts.apis.io/askcrawl/packages/askcrawl-packages.yml
  title: ''
  type: SDKs
  url: packages/askcrawl-packages.yml
- group: build
  href: https://artifacts.apis.io/askcrawl/packages/askcrawl-packages.yml
  title: ''
  type: Packages
  url: packages/askcrawl-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.askcrawl.com/status/
- group: auth
  title: ''
  type: Security
  url: https://www.askcrawl.com/security/
- group: start
  title: ''
  type: Sandbox
  url: https://www.askcrawl.com/console/
- group: start
  title: ''
  type: Login
  url: https://www.askcrawl.com/signin/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.askcrawl.com/changelog/
- group: auth
  href: https://artifacts.apis.io/askcrawl/security/askcrawl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/askcrawl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/askcrawl/security/askcrawl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askcrawl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.askcrawl.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.askcrawl.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.askcrawl.com/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.askcrawl.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.askcrawl.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.askcrawl.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/askcrawlhq
created: '2026-12-05'
description: 'AskCrawl is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://www.askcrawl.com/og/en/home.png
json_schemas:
- name: Account
  property_count: 6
  slug: askcrawl-account
- name: Answer
  property_count: 28
  slug: askcrawl-answer
- name: CatalogCapability
  property_count: 15
  slug: askcrawl-catalog-capability
- name: CatalogEngine
  property_count: 17
  slug: askcrawl-catalog-engine
- name: Catalog
  property_count: 7
  slug: askcrawl-catalog
- name: Job
  property_count: 16
  slug: askcrawl-job
jsonld:
- class_count: 60
  name: Askcrawl Context
  property_count: 248
  slug: askcrawl-context
layout: provider
modified: '2026-12-05'
name: AskCrawl
nav: Providers
network: true
overview: 'AskCrawl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Answers API, Catalog API, and 10 more. Tagged areas include AI Answers, Data API, Search, Developer Tools, and Citations.


  The AskCrawl catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AskCrawl''s developer surface includes getting-started guide, changelog, authentication, sandbox, documentation, API reference, pricing, and 29 more developer resources.'
plans:
- name: AskCrawl Plans Pricing
  plan_count: 1
  slug: askcrawl-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: AskCrawl API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: askcrawl-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.27
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/askcrawl/askcrawl-2026-12-08T193148.png
security:
- kind: authentication
  name: AskCrawl Authentication
  slug: askcrawl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AskCrawl Domain Security
  slug: askcrawl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AskCrawl Vulnerability Disclosure
  slug: askcrawl-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: askcrawl-create-and-list-answers
  slug: askcrawl-create-and-list-answers
  url: https://artifacts.apis.io/askcrawl/skills/askcrawl-create-and-list-answers.md
- name: askcrawl-questions-research
  slug: askcrawl-questions-research
  url: https://artifacts.apis.io/askcrawl/skills/askcrawl-questions-research.md
- name: askcrawl-reports-visibility-compare
  slug: askcrawl-reports-visibility-compare
  url: https://artifacts.apis.io/askcrawl/skills/askcrawl-reports-visibility-compare.md
- name: askcrawl-web-page-screenshot-and-links
  slug: askcrawl-web-page-screenshot-and-links
  url: https://artifacts.apis.io/askcrawl/skills/askcrawl-web-page-screenshot-and-links.md
slug: askcrawl
tags:
- AI Answers
- Data API
- Search
- Developer Tools
- Citations
website: https://www.askcrawl.com
---
