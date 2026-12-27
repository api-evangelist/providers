---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Generect Agentic Access
  operation_count: 53
  slug: generect-com-agentic-access
  summary_line: 53 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Login and get user info
  name: Generect 1. Auth API
  slug: generect-com-1-auth-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Find phone numbers for leads.
  name: Generect 10. Phone API
  slug: generect-com-10-phone-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Register and manage async job notifications.
  name: Generect 11. Webhooks API
  slug: generect-com-11-webhooks-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: List of latest transactions in your account
  name: Generect 2. Transactions API
  slug: generect-com-2-transactions-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Fetch information about leads by _link/name/ICP_.
  name: Generect 3. Leads API
  slug: generect-com-3-leads-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Fetch information about companies by link/name/ICP.
  name: Generect 4. Companies API
  slug: generect-com-4-companies-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Search masked database leads for preview and reveal workflows.
  name: Generect 5. Preview API
  slug: generect-com-5-preview-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Enrich leads and companies by internal or external identifiers.
  name: Generect 6. Enrich API
  slug: generect-com-6-enrich-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Find and validate email addresses.
  name: Generect 7. Email API
  slug: generect-com-7-email-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Account profile, usage, and transactions.
  name: Generect 8. Accounts API
  slug: generect-com-8-accounts-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: Database and realtime lead, company, and company-lead search.
  name: Generect 9. Search API
  slug: generect-com-9-search-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: The Auth API from Generect — 1 operation(s) for auth.
  name: Generect Auth API
  slug: generect-com-auth-api
- baseURL: https://api.generect.com
  baseurl_source: declared
  description: The Linked In API from Generect — 2 operation(s) for linked in.
  name: Generect Linked In API
  slug: generect-com-linked-in-api
artifact_total: 40
asyncapis:
- description: ''
  name: Generect Com Webhooks
  slug: generect-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/generect-com/capabilities/generect-com-capability-edges.yml
  title: Generect Business Capability Map
  type: CapabilityMap
  url: capabilities/generect-com-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.generect.com/api-reference/quickstart
- group: agent
  href: https://artifacts.apis.io/generect-com/agentic-access/generect-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/generect-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/generect-com/plans/generect-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/generect-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/generect-com/rules/generect-com-rules.yml
  title: ''
  type: Spectral
  url: rules/generect-com-rules.yml
- group: design
  href: https://artifacts.apis.io/generect-com/json-ld/generect-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/generect-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/generect-com/vocabulary/generect-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/generect-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/generect-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/generect-com/asyncapi/generect-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/generect-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/generect-com/data-model/generect-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/generect-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/generect-com/authentication/generect-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/generect-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/generect-com/errors/generect-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/generect-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/generect-com/conformance/generect-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/generect-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/generect-com/llms/generect-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/generect-com-llms.txt
- group: other
  href: https://artifacts.apis.io/generect-com/a2a/generect-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/generect-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/generect-com/hosts/generect-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/generect-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/generect-com/vendors/generect-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/generect-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/generect-com/packages/generect-com-packages.yml
  title: ''
  type: SDKs
  url: packages/generect-com-packages.yml
- group: build
  href: https://artifacts.apis.io/generect-com/packages/generect-com-packages.yml
  title: ''
  type: Packages
  url: packages/generect-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://generect.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://generect.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://generect.com/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.generect.com/billing/pricing.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/generect
- group: auth
  href: https://artifacts.apis.io/generect-com/security/generect-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/generect-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://generect.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.generect.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.generect.com/api-reference/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.generect.com/
- group: company
  title: ''
  type: Blog
  url: https://generect.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/generect/generect_mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/generect/pqc-check
created: '2026-11-09'
description: Generect provides a real-time B2B lead generation search engine designed for agencies, sales teams, and growth-focused businesses. It offers qualified, verified leads, enabling users to scale smarter, automate enrichment, and integrate lead data via APIs. The platform supports multiple use cases from SaaS to enterprise, delivering up-to-date contact information and a resource hub for developers.
image: https://generect.com/wp-content/uploads/2026/10/og-7-generect-e9c6cd.png
json_schemas:
- name: AccountTokenAnalyticsResponse
  property_count: 1
  slug: generect-com-account-token-analytics-response
- name: BulkStatusResponse
  property_count: 2
  slug: generect-com-bulk-status-response
- name: BulkSubmitResponse
  property_count: 2
  slug: generect-com-bulk-submit-response
- name: CompanyBulkEnrichRequest
  property_count: 1
  slug: generect-com-company-bulk-enrich-request
- name: DatabaseCompanySearchRequest
  property_count: 16
  slug: generect-com-database-company-search-request
- name: DatabaseLeadSearchRequest
  property_count: 23
  slug: generect-com-database-lead-search-request
- name: EmailFindResponse
  property_count: 2
  slug: generect-com-email-find-response
- name: EmailValidateResponse
  property_count: 2
  slug: generect-com-email-validate-response
- name: By Name and Company
  property_count: 4
  slug: generect-com-phone-find-by-name-request
- name: PhoneFindResponse
  property_count: 2
  slug: generect-com-phone-find-response
- name: PreviewCountResponse
  property_count: 2
  slug: generect-com-preview-count-response
- name: PreviewLeadsResponse
  property_count: 2
  slug: generect-com-preview-leads-response
- name: RealtimeCompanySearchRequest
  property_count: 26
  slug: generect-com-realtime-company-search-request
- name: RealtimeLeadSearchRequest
  property_count: 49
  slug: generect-com-realtime-lead-search-request
- name: WebhookList
  property_count: 0
  slug: generect-com-webhook-list
- name: Webhook
  property_count: 7
  slug: generect-com-webhook
- name: WebhookTestResponse
  property_count: 2
  slug: generect-com-webhook-test-response
jsonld:
- class_count: 35
  name: Generect Com Context
  property_count: 165
  slug: generect-com-context
layout: provider
modified: '2026-11-09'
name: Generect
nav: Providers
network: true
overview: 'Generect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including 1. Auth API, 10. Phone API, 11. Webhooks API, and 10 more. Tagged areas include B2B, Lead Generation, Real-Time Data, and Software-as-a-Service.


  The Generect catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Generect''s developer surface includes getting-started guide, authentication, changelog, pricing, documentation, API reference, engineering blog, and 25 more developer resources.'
plans:
- name: Generect Plans Pricing
  plan_count: 2
  slug: generect-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Generect API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 11
  slug: generect-com-rules
score:
  band: developing
  composite: 52.3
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
    base: 52.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.33
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 70.9
    developer_ergonomics: 59.9
    discoverability: 64.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
    skills: derived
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
screenshot: https://apis.io/screenshots/generect-com/generect-com-2026-12-08T211628.png
security:
- kind: authentication
  name: Generect Authentication
  slug: generect-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Generect Domain Security
  slug: generect-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: generect-com-auth-login-getme
  slug: generect-com-auth-login-getme
  url: https://artifacts.apis.io/generect-com/skills/generect-com-auth-login-getme.md
- name: generect-com-get-companies-by-icp
  slug: generect-com-get-companies-by-icp
  url: https://artifacts.apis.io/generect-com/skills/generect-com-get-companies-by-icp.md
- name: generect-com-get-leads-by-icp
  slug: generect-com-get-leads-by-icp
  url: https://artifacts.apis.io/generect-com/skills/generect-com-get-leads-by-icp.md
slug: generect-com
tags:
- B2B
- Lead Generation
- Real-Time Data
- Software-as-a-Service
website: https://generect.com/
---
