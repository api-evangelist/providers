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
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SmartMoving Agentic Access
  operation_count: 24
  slug: smartmoving-agentic-access
  summary_line: 24 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Customer (contact / account) records.
  name: SmartMoving Customers API
  slug: smartmoving-customers-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Jobs (booked moves) attached to opportunities.
  name: SmartMoving Jobs API
  slug: smartmoving-jobs-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Inbound lead intake from websites and third-party providers.
  name: SmartMoving Lead Provider API
  slug: smartmoving-lead-provider-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Sales pipeline leads and their statuses.
  name: SmartMoving Leads API
  slug: smartmoving-leads-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Sales opportunities - quotes and estimates.
  name: SmartMoving Opportunities API
  slug: smartmoving-opportunities-api
- baseURL: https://api.smartmoving.com/api
  baseurl_source: declared
  description: Account lookup data - branches, users, service types, referral sources.
  name: SmartMoving Reference Data API
  slug: smartmoving-reference-data-api
artifact_total: 33
collections:
- collection_type: open
  name: SmartMoving Open Customers API
  slug: open-smartmoving-customers-api
- collection_type: open
  name: SmartMoving Open Customers Jobs API
  slug: open-smartmoving-jobs-api
- collection_type: open
  name: SmartMoving Open Customers Lead Provider API
  slug: open-smartmoving-lead-provider-api
- collection_type: open
  name: SmartMoving Open Customers Leads API
  slug: open-smartmoving-leads-api
- collection_type: open
  name: SmartMoving Open Customers Opportunities API
  slug: open-smartmoving-opportunities-api
- collection_type: open
  name: SmartMoving Open Customers Reference Data API
  slug: open-smartmoving-reference-data-api
- collection_type: open
  name: SmartMoving Open API
  slug: open-smartmoving
common:
- group: agent
  href: https://artifacts.apis.io/smartmoving/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smartmoving/rules/smartmoving-rules.yml
  title: ''
  type: Spectral
  url: rules/smartmoving-rules.yml
- group: design
  href: https://artifacts.apis.io/smartmoving/json-ld/smartmoving-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartmoving-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartmoving/vocabulary/smartmoving-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartmoving-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smartmoving/data-model/smartmoving-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartmoving-data-model.yml
- group: design
  href: https://artifacts.apis.io/smartmoving/errors/smartmoving-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartmoving-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smartmoving/conformance/smartmoving-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartmoving-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartmoving/llms/smartmoving-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartmoving-llms.txt
- group: auth
  href: https://artifacts.apis.io/smartmoving/well-known/smartmoving-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smartmoving-help-security.txt
- group: agent
  href: https://artifacts.apis.io/smartmoving/well-known/smartmoving-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartmoving-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartmoving/hosts/smartmoving-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartmoving-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartmoving/vendors/smartmoving-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartmoving-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.smartmoving.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartmoving.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartmoving.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: http://help.smartmoving.com/en/articles/13553177-how-to-prepare-for-smartmoving-onboarding-and-kickoff
- group: other
  href: https://artifacts.apis.io/smartmoving/capabilities/smartmoving-capability-edges.yml
  title: SmartMoving Business Capability Map
  type: CapabilityMap
  url: capabilities/smartmoving-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smartmoving/agentic-access/smartmoving-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartmoving-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartmoving/security/smartmoving-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartmoving-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smartmoving/authentication/smartmoving-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartmoving-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartmoving.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartmoving-software
- group: docs
  title: ''
  type: Documentation
  url: https://help.smartmoving.com/en/articles/9739804-smartmoving-s-open-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://smartmoving-prod-api-management.developer.azure-api.net/
- group: commercial
  href: https://artifacts.apis.io/smartmoving/plans/smartmoving-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartmoving-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smartmoving/rate-limits/smartmoving-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartmoving-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartmoving/finops/smartmoving-finops.yml
  title: ''
  type: FinOps
  url: finops/smartmoving-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.smartmoving.com/blog/rss.xml
coverage:
  checked: '2026-12-12'
  detail: Developer portal pages are JavaScript-rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.smartmoving.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-04'
description: SmartMoving is an all-in-one CRM and operations platform for moving companies, covering lead capture, sales and estimating, booking, dispatch and scheduling, storage, and customer follow-up. SmartMoving exposes a documented Open API (Azure API Management) to Growth Plan customers, authenticated with an x-api-key header, that reads and writes the platform's core CRM objects - customers, opportunities (quotes/estimates), leads, jobs/moves, payments, and follow-ups - plus a free, universally available Lead API for pushing new leads into an account from any lead provider or website. The API is offered in two tiers - Basic (read-only, for reporting and analytics) and Premium (read/write plus webhooks, for full integration and automation).
finops:
- has_sources: true
  method: generated
  name: SmartMoving Finops
  primary_unit: ''
  service_category: Business Software - Moving CRM
  slug: smartmoving-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartmoving.png
json_schemas:
- name: Branch
  property_count: 4
  slug: smartmoving-branch
- name: CustomerList
  property_count: 4
  slug: smartmoving-customer-list
- name: Customer
  property_count: 6
  slug: smartmoving-customer
- name: Job
  property_count: 6
  slug: smartmoving-job
- name: LeadList
  property_count: 4
  slug: smartmoving-lead-list
- name: Lead
  property_count: 9
  slug: smartmoving-lead
- name: Opportunity
  property_count: 8
  slug: smartmoving-opportunity
- name: Payment
  property_count: 5
  slug: smartmoving-payment
- name: ProviderLead
  property_count: 26
  slug: smartmoving-provider-lead
- name: User
  property_count: 4
  slug: smartmoving-user
jsonld:
- class_count: 11
  name: Smartmoving Context
  property_count: 57
  slug: smartmoving-context
layout: provider
modified: '2026-07-04'
name: SmartMoving
nav: Providers
network: true
overview: 'SmartMoving publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Customers API, Jobs API, Lead Provider API, and 3 more. Tagged areas include Moving Software, CRM, Field Service Management, Moving Company, and Lead Management.


  The SmartMoving catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SmartMoving''s developer surface includes support, pricing, getting-started guide, authentication, documentation, engineering blog, and 22 more developer resources.'
plans:
- name: SmartMoving Plans Pricing
  plan_count: 3
  slug: smartmoving-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: SmartMoving Rate Limits
  slug: smartmoving-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: SmartMoving API Rules
  rule_count: 69
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 3
  slug: smartmoving-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 14.8
    developer_ergonomics: 58.7
    discoverability: 83.9
    operational_transparency: 16.7
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smartmoving/smartmoving-2026-09-02T155934.png
security:
- kind: authentication
  name: SmartMoving Authentication
  slug: smartmoving-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SmartMoving Domain Security
  slug: smartmoving-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: smartmoving-create-and-retrieve-customer
  slug: smartmoving-create-and-retrieve-customer
  url: https://artifacts.apis.io/smartmoving/skills/smartmoving-create-and-retrieve-customer.md
- name: smartmoving-get-opportunity-with-payments
  slug: smartmoving-get-opportunity-with-payments
  url: https://artifacts.apis.io/smartmoving/skills/smartmoving-get-opportunity-with-payments.md
slug: smartmoving
tags:
- Moving Software
- CRM
- Field Service Management
- Moving Company
- Lead Management
- Dispatch
website: https://www.smartmoving.com
---
