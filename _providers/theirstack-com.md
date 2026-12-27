---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: TheirStack Agentic Access
  operation_count: 60
  slug: theirstack-com-agentic-access
  summary_line: 60 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: The API Keys API from TheirStack — 2 operation(s) for api keys.
  name: TheirStack API Keys API
  slug: theirstack-com-api-keys-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: The App URLs API from TheirStack — 1 operation(s) for app urls.
  name: TheirStack App URLs API
  slug: theirstack-com-app-urls-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: The Billing API from TheirStack — 1 operation(s) for billing.
  name: TheirStack Billing API
  slug: theirstack-com-billing-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: Catalog with the unique values that you can pass to some filters, such as technologies, industries...
  name: TheirStack Catalog API
  slug: theirstack-com-catalog-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: The endpoints in this section let you search for companies with multiple filters, as well as getting technographics info about companies.
  name: TheirStack Companies API
  slug: theirstack-com-companies-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: Company lists are a collection of company identifiers. Currently we use company names as identifiers. Company Lists can be used in other endpoints, such as the job search endpoint or the company searc
  name: TheirStack Company Lists API
  slug: theirstack-com-company-lists-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: The Credit Consumption API from TheirStack — 2 operation(s) for credit consumption.
  name: TheirStack Credit Consumption API
  slug: theirstack-com-credit-consumption-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: Datasets are a way to get data from TheirStack. We publish datasets of companies, jobs, and technographics, available via S3 as flat files. If you're interested in accessing our data this way, contact
  name: TheirStack Datasets API
  slug: theirstack-com-datasets-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: The Email Preferences API from TheirStack — 2 operation(s) for email preferences.
  name: TheirStack Email Preferences API
  slug: theirstack-com-email-preferences-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: Operations with jobs
  name: TheirStack Jobs API
  slug: theirstack-com-jobs-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: The Requests API from TheirStack — 5 operation(s) for requests.
  name: TheirStack Requests API
  slug: theirstack-com-requests-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: Saved searches let you save a search query so you can reuse it later. You can save a search by clicking on the 'Save' button on the top of the search results page on app.theirstack.com. You can also c
  name: TheirStack Saved Searches API
  slug: theirstack-com-saved-searches-api
- baseURL: https://api.theirstack.com
  baseurl_source: declared
  description: 'Webhooks allow you to receive real-time notifications when events occur (new jobs, new companies) that match your saved search criteria. Configure webhooks to trigger actions in external systems like '
  name: TheirStack Webhooks API
  slug: theirstack-com-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Theirstack Com Webhooks
  slug: theirstack-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/theirstack-com/capabilities/theirstack-com-capability-edges.yml
  title: TheirStack Business Capability Map
  type: CapabilityMap
  url: capabilities/theirstack-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/theirstack-com/agentic-access/theirstack-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/theirstack-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/theirstack-com/rate-limits/theirstack-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/theirstack-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/theirstack-com/plans/theirstack-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theirstack-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/theirstack-com/rules/theirstack-com-rules.yml
  title: ''
  type: Spectral
  url: rules/theirstack-com-rules.yml
- group: design
  href: https://artifacts.apis.io/theirstack-com/json-ld/theirstack-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/theirstack-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/theirstack-com/vocabulary/theirstack-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/theirstack-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/theirstack-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/theirstack-com/asyncapi/theirstack-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/theirstack-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/theirstack-com/data-model/theirstack-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/theirstack-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/theirstack-com/cli/theirstack-com-cli.yml
  title: ''
  type: CLI
  url: cli/theirstack-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/theirstack-com/changelog/theirstack-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/theirstack-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/theirstack-com/conventions/theirstack-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/theirstack-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/theirstack-com/authentication/theirstack-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/theirstack-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://theirstack.com/en/docs/api-reference/versioning
- group: design
  href: https://artifacts.apis.io/theirstack-com/lifecycle/theirstack-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/theirstack-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/theirstack-com/errors/theirstack-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theirstack-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theirstack-com/conformance/theirstack-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theirstack-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theirstack-com/llms/theirstack-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theirstack-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theirstack-com/well-known/theirstack-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theirstack-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theirstack-com/hosts/theirstack-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theirstack-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theirstack-com/vendors/theirstack-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theirstack-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://theirstack.com/en/docs/api-reference/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.theirstack.com\
- group: auth
  href: https://artifacts.apis.io/theirstack-com/security/theirstack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theirstack-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theirstack.com/
- group: docs
  title: ''
  type: APIReference
  url: https://theirstack.com/en/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://theirstack.com/en/blog
- group: docs
  title: ''
  type: Documentation
  url: https://theirstack.com/en/docs/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://theirstack.com/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theirstack.com/en/docs/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theirstack.com/en/docs/legal/terms-and-conditions
- group: design
  title: ''
  type: Webhooks
  url: https://theirstack.com/en/glossary/webhook
created: '2026-11-25'
description: TheirStack provides technology usage and hiring signals data, enabling companies to discover which organizations use specific tech stacks, understand buying intent, and access job posting information. The platform aggregates data on 33,000 technologies, offering APIs for searching companies, retrieving technographic details, and integrating hiring signals into sales and marketing workflows. TheirStack aims to help businesses target prospects more effectively and enrich their own data products with comprehensive tech and hiring insights.
image: https://theirstack.com/api/og-image/blog?title=Find+your+next+customer+through+tech+stack+and+hiring+signals
json_schemas:
- name: CompanySearchFilters
  property_count: 71
  slug: theirstack-com-company-search-filters-input
- name: JobSearchFilters
  property_count: 122
  slug: theirstack-com-job-search-filters-input
- name: SavedSearchResponseV0
  property_count: 18
  slug: theirstack-com-saved-search-response-v0
- name: SavedSearch
  property_count: 18
  slug: theirstack-com-saved-search
- name: TechnographicsFilters
  property_count: 25
  slug: theirstack-com-technographics-filters
- name: WebhookResponseV0
  property_count: 19
  slug: theirstack-com-webhook-response-v0
jsonld:
- class_count: 120
  name: Theirstack Com Context
  property_count: 444
  slug: theirstack-com-context
layout: provider
modified: '2026-11-25'
name: TheirStack
nav: Providers
network: true
overview: 'TheirStack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including API Keys API, App URLs API, Billing API, and 10 more. Tagged areas include Technology, Data, Hiring, and Software-as-a-Service.


  The TheirStack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TheirStack''s developer surface includes CLI, changelog, authentication, getting-started guide, API reference, engineering blog, documentation, and 26 more developer resources.'
plans:
- name: TheirStack Plans Pricing
  plan_count: 19
  slug: theirstack-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: TheirStack Rate Limits
  slug: theirstack-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: TheirStack API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 11
  slug: theirstack-com-rules
score:
  band: strong
  composite: 60.0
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
    base: 59.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.96
  coverage:
    artifact_dirs: 31
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 76.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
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
security:
- kind: authentication
  name: TheirStack Authentication
  slug: theirstack-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TheirStack Domain Security
  slug: theirstack-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: theirstack-com-company-profile
  slug: theirstack-com-company-profile
  url: https://artifacts.apis.io/theirstack-com/skills/theirstack-com-company-profile.md
- name: theirstack-com-create-and-export-company-list
  slug: theirstack-com-create-and-export-company-list
  url: https://artifacts.apis.io/theirstack-com/skills/theirstack-com-create-and-export-company-list.md
- name: theirstack-com-create-and-test-webhook
  slug: theirstack-com-create-and-test-webhook
  url: https://artifacts.apis.io/theirstack-com/skills/theirstack-com-create-and-test-webhook.md
- name: theirstack-com-dataset-credentials
  slug: theirstack-com-dataset-credentials
  url: https://artifacts.apis.io/theirstack-com/skills/theirstack-com-dataset-credentials.md
- name: theirstack-com-manage-saved-search
  slug: theirstack-com-manage-saved-search
  url: https://artifacts.apis.io/theirstack-com/skills/theirstack-com-manage-saved-search.md
slug: theirstack-com
tags:
- Technology
- Data
- Hiring
- Software-as-a-Service
website: https://theirstack.com/
---
