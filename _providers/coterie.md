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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Coterie Insurance Agentic Access
  operation_count: 13
  slug: coterie-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Commercial applications describing the insured business.
  name: Coterie Insurance Applications API
  slug: coterie-applications-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Policy documents and proposals.
  name: Coterie Insurance Documents API
  slug: coterie-documents-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Industry / NAICS classification lookup.
  name: Coterie Insurance Industry API
  slug: coterie-industry-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Binding and issuing policies from bindable quotes.
  name: Coterie Insurance Policies API
  slug: coterie-policies-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Rated, bindable quotes and underwriting questions.
  name: Coterie Insurance Quotes API
  slug: coterie-quotes-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Webhook subscription management.
  name: Coterie Insurance Webhooks API
  slug: coterie-webhooks-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: The Authentication API from Coterie Insurance, for authentication.
  name: Coterie Insurance Authentication API
  slug: coterie-authentication-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: The Health Monitoring API from Coterie Insurance, for health monitoring.
  name: Coterie Insurance Health Monitoring API
  slug: coterie-health-monitoring-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: The Policy API from Coterie Insurance, for policy.
  name: Coterie Insurance Policy API
  slug: coterie-policy-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: The Quote API from Coterie Insurance, for quote.
  name: Coterie Insurance Quote API
  slug: coterie-quote-api
artifact_total: 40
collections:
- collection_type: open
  name: Coterie Commercial Insurance Applications API
  slug: open-coterie-applications-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Documents API
  slug: open-coterie-documents-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Industry API
  slug: open-coterie-industry-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Policies API
  slug: open-coterie-policies-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Quotes API
  slug: open-coterie-quotes-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Webhooks API
  slug: open-coterie-webhooks-api
- collection_type: open
  name: Coterie Commercial Insurance API
  slug: open-coterie
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coterieinsurance.com/developers
- group: company
  title: ''
  type: Blog
  url: https://coterieinsurance.com/blog
- group: design
  href: https://artifacts.apis.io/coterie/rules/coterie-rules.yml
  title: ''
  type: Spectral
  url: rules/coterie-rules.yml
- group: design
  href: https://artifacts.apis.io/coterie/json-ld/coterie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coterie-context.jsonld
- group: design
  href: https://artifacts.apis.io/coterie/vocabulary/coterie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coterie-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coterie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coterie/data-model/coterie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coterie-data-model.yml
- group: design
  href: https://artifacts.apis.io/coterie/errors/coterie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coterie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coterie/conformance/coterie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coterie-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coterie/well-known/coterie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coterie-well-known.yml
- group: other
  href: https://artifacts.apis.io/coterie/hosts/coterie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coterie-hosts.yml
- group: other
  href: https://artifacts.apis.io/coterie/vendors/coterie-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coterie-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coterieinsurance.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://coterieinsurance.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coterieinsurance.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coterieinsurance.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://coterieinsurance.com/newsroom/
- group: start
  title: ''
  type: Login
  url: https://dashboard.coterieinsurance.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://developer.coterieinsurance.com/distribution-api
- group: other
  href: https://artifacts.apis.io/coterie/capabilities/coterie-capability-edges.yml
  title: Coterie Insurance Business Capability Map
  type: X-CapabilityMap
  url: capabilities/coterie-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coterie/agentic-access/coterie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coterie-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coterie/security/coterie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coterie-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coterie/authentication/coterie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coterie-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoterieInsure
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coterieinsurance
- group: company
  title: ''
  type: Website
  url: https://coterieinsurance.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coterieinsurance.com/
- group: commercial
  href: https://artifacts.apis.io/coterie/plans/coterie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coterie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coterie/rate-limits/coterie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coterie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coterie/finops/coterie-finops.yml
  title: ''
  type: FinOps
  url: finops/coterie-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.coterieinsurance.com/feed
created: '2026-06-25'
description: Coterie Insurance is a technology-first commercial insurance provider for small businesses, offering Business Owners Policy (BOP), General Liability (GL), Professional Liability (PL), and Workers' Compensation (WC). Its REST API lets appointed agents and digital partners build applications, generate bindable quotes, bind and issue policies, look up industry/NAICS classifications, retrieve policy documents, and subscribe to webhooks for an embedded small-business insurance experience.
finops:
- has_sources: true
  method: generated
  name: Coterie Insurance Finops
  primary_unit: ''
  service_category: Insurance
  slug: coterie-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coterie.png
json_schemas:
- name: ApplicationResponse
  property_count: 10
  slug: coterie-application-response
- name: Application
  property_count: 8
  slug: coterie-application
- name: BindRequest
  property_count: 4
  slug: coterie-bind-request
- name: Document
  property_count: 4
  slug: coterie-document
- name: IndustryClassification
  property_count: 4
  slug: coterie-industry-classification
- name: PolicyResponse
  property_count: 7
  slug: coterie-policy-response
- name: QuoteRequest
  property_count: 2
  slug: coterie-quote-request
- name: QuoteResponse
  property_count: 6
  slug: coterie-quote-response
- name: UnderwritingQuestion
  property_count: 4
  slug: coterie-underwriting-question
- name: Webhook
  property_count: 4
  slug: coterie-webhook
jsonld:
- class_count: 105
  name: Coterie Context
  property_count: 208
  slug: coterie-context
layout: provider
modified: '2026-06-25'
name: Coterie Insurance
nav: Providers
network: true
overview: 'Coterie Insurance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Applications API, Documents API, Industry API, and 7 more. Tagged areas include Fintech, Insurance, Commercial Insurance, Small Business, and Embedded Insurance.


  The Coterie Insurance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coterie Insurance''s developer surface includes engineering blog, support, API reference, authentication, documentation, and 26 more developer resources.'
plans:
- name: Coterie Insurance Plans Pricing
  plan_count: 2
  slug: coterie-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Coterie Insurance Rate Limits
  slug: coterie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Coterie Insurance API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 5
    warn: 7
  slug: coterie-rules
scopes:
- name: Coterie Insurance Scopes
  scope_count: 0
  slug: coterie-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 16.6
      score: 26.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.26
  coverage:
    artifact_dirs: 30
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.9
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 60.8
    developer_ergonomics: 47.1
    discoverability: 67.9
    operational_transparency: 23.8
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 60.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coterie/coterie-2026-07-25T210459.png
security:
- kind: authentication
  name: Coterie Insurance Authentication
  slug: coterie-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Coterie Insurance Domain Security
  slug: coterie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: coterie-bind-and-retrieve-policy
  slug: coterie-bind-and-retrieve-policy
  url: https://artifacts.apis.io/coterie/skills/coterie-bind-and-retrieve-policy.md
- name: coterie-manage-application
  slug: coterie-manage-application
  url: https://artifacts.apis.io/coterie/skills/coterie-manage-application.md
- name: coterie-manage-webhooks
  slug: coterie-manage-webhooks
  url: https://artifacts.apis.io/coterie/skills/coterie-manage-webhooks.md
- name: coterie-quotes-workflow
  slug: coterie-quotes-workflow
  url: https://artifacts.apis.io/coterie/skills/coterie-quotes-workflow.md
slug: coterie
tags:
- Fintech
- Insurance
- Commercial Insurance
- Small Business
- Embedded Insurance
- Insurtech
website: https://coterieinsurance.com/
---
