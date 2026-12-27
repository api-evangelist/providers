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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The Attachments API from Clearstory, for attachments.
  name: Clearstory Attachments API
  slug: extracker-attachments-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The Change Notifications API from Clearstory, for change notifications.
  name: Clearstory Change Notifications API
  slug: extracker-change-notifications-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The Change Order Requests API from Clearstory, for change order requests.
  name: Clearstory Change Order Requests API
  slug: extracker-change-order-requests-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The Companies API from Clearstory, for companies.
  name: Clearstory Companies API
  slug: extracker-companies-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The Contracts API from Clearstory, for contracts.
  name: Clearstory Contracts API
  slug: extracker-contracts-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The Customers API from Clearstory, for customers.
  name: Clearstory Customers API
  slug: extracker-customers-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The Labels API from Clearstory, for labels.
  name: Clearstory Labels API
  slug: extracker-labels-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: Labor, material, equipment, and other rates.
  name: Clearstory LMEO Rates API
  slug: extracker-lmeo-rates-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The Projects API from Clearstory, for projects.
  name: Clearstory Projects API
  slug: extracker-projects-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The Reason Categories API from Clearstory, for reason categories.
  name: Clearstory Reason Categories API
  slug: extracker-reason-categories-api
- baseURL: https://web-api.clearstory.build/
  baseurl_source: declared
  description: The T&M Tags API from Clearstory, for t&m tags.
  name: Clearstory T&M Tags API
  slug: extracker-t-m-tags-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/extracker/capabilities/extracker-capability-edges.yml
  title: Clearstory Business Capability Map
  type: CapabilityMap
  url: capabilities/extracker-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/extracker/plans/extracker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extracker-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/extracker/rules/extracker-rules.yml
  title: ''
  type: Spectral
  url: rules/extracker-rules.yml
- group: design
  href: https://artifacts.apis.io/extracker/json-ld/extracker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/extracker-context.jsonld
- group: design
  href: https://artifacts.apis.io/extracker/vocabulary/extracker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/extracker-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/extracker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/extracker/data-model/extracker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/extracker-data-model.yml
- group: design
  href: https://artifacts.apis.io/extracker/errors/extracker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/extracker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/extracker/conformance/extracker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/extracker-conformance.yml
- group: other
  href: https://artifacts.apis.io/extracker/hosts/extracker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/extracker-hosts.yml
- group: other
  href: https://artifacts.apis.io/extracker/vendors/extracker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/extracker-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clearstory.build/
- group: commercial
  href: https://www.clearstory.build/privacy-notice
  title: ''
  type: PrivacyPolicy
  url: https://www.clearstory.build/privacy-notice?__hstc=233546881.bc44621a673e0b9619413e3eadfb8953.1698209838657.1707733893329.1707738970979.35&__hssc=233546881.380.1707738970979&__hsfp=1994529184
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clearstory.build/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clearstory.build/
- group: docs
  title: ''
  type: APIReference
  url: https://io.clearstory.build/clearstory/docs
- group: auth
  href: https://artifacts.apis.io/extracker/authentication/extracker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/extracker-authentication.yml
- group: auth
  href: https://artifacts.apis.io/extracker/security/extracker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/extracker-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/extracker/security/extracker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extracker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clearstory.build
created: '2026-12-01'
description: Clearstory, formerly Extracker, provides change order management software for construction teams. The platform helps general contractors, specialty contractors, and owners capture risk, control costs, and streamline approvals through AI‑powered tools, real‑time allowances, and integrated ERP sync. It aims to reduce manual tracking, improve forecasting, and accelerate project closeouts, delivering transparency and efficiency across the construction lifecycle.
image: https://www.clearstory.build/hubfs/Hero%20image-1.svg
json_schemas:
- name: ChangeNotification
  property_count: 25
  slug: extracker-change-notification
- name: ChangeOrderRequest
  property_count: 59
  slug: extracker-change-order-request
- name: CreateProjectParams
  property_count: 18
  slug: extracker-create-project-params
- name: TMTagDetail
  property_count: 36
  slug: extracker-tmtag-detail
- name: TMTag
  property_count: 28
  slug: extracker-tmtag
- name: UpdateProjectParams
  property_count: 15
  slug: extracker-update-project-params
jsonld:
- class_count: 80
  name: Extracker Context
  property_count: 227
  slug: extracker-context
layout: provider
modified: '2026-12-01'
name: Clearstory
nav: Providers
network: true
overview: 'Clearstory publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Attachments API, Change Notifications API, Change Order Requests API, and 8 more. Tagged areas include Construction, Change Management, Software, Artificial Intelligence, and Project Management.


  The Clearstory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clearstory''s developer surface includes pricing, documentation, API reference, authentication, and 16 more developer resources.'
plans:
- name: Clearstory Plans Pricing
  plan_count: 3
  slug: extracker-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Clearstory API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 8
  slug: extracker-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.6
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clearstory Authentication
  slug: extracker-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Clearstory Domain Security
  slug: extracker-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Clearstory Trust Center
  slug: extracker-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: extracker-list-customers
  slug: extracker-list-customers
  url: https://artifacts.apis.io/extracker/skills/extracker-list-customers.md
- name: extracker-tm-tags-manage
  slug: extracker-tm-tags-manage
  url: https://artifacts.apis.io/extracker/skills/extracker-tm-tags-manage.md
slug: extracker
tags:
- Construction
- Change Management
- Software
- Artificial Intelligence
- Project Management
website: https://www.clearstory.build
---
