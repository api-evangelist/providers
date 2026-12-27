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
  band: agent-ready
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Ribbiot Agentic Access
  operation_count: 21
  slug: ribbiot-agentic-access
  summary_line: 21 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.ribbiot.com
  baseurl_source: declared
  description: The Changelog API from Ribbiot, for changelog.
  name: Ribbiot Changelog API
  slug: ribbiot-changelog-api
- baseURL: https://api.ribbiot.com
  baseurl_source: declared
  description: The Customers API from Ribbiot, for customers.
  name: Ribbiot Customers API
  slug: ribbiot-customers-api
- baseURL: https://api.ribbiot.com
  baseurl_source: declared
  description: The Health API from Ribbiot, for health.
  name: Ribbiot Health API
  slug: ribbiot-health-api
- baseURL: https://api.ribbiot.com
  baseurl_source: declared
  description: The Jobs API from Ribbiot, for jobs.
  name: Ribbiot Jobs API
  slug: ribbiot-jobs-api
- baseURL: https://api.ribbiot.com
  baseurl_source: declared
  description: The Openapi.json API from Ribbiot, for openapi.json.
  name: Ribbiot Openapi.json API
  slug: ribbiot-openapi-json-api
- baseURL: https://api.ribbiot.com
  baseurl_source: declared
  description: The Roles API from Ribbiot, for roles.
  name: Ribbiot Roles API
  slug: ribbiot-roles-api
- baseURL: https://api.ribbiot.com
  baseurl_source: declared
  description: The Status API from Ribbiot, for status.
  name: Ribbiot Status API
  slug: ribbiot-status-api
- baseURL: https://api.ribbiot.com
  baseurl_source: declared
  description: The Users API from Ribbiot, for users.
  name: Ribbiot Users API
  slug: ribbiot-users-api
- baseURL: https://api.ribbiot.com
  baseurl_source: declared
  description: The Vendors API from Ribbiot, for vendors.
  name: Ribbiot Vendors API
  slug: ribbiot-vendors-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/ribbiot/agentic-access/ribbiot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ribbiot-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ribbiot/plans/ribbiot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ribbiot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ribbiot/rules/ribbiot-rules.yml
  title: ''
  type: Spectral
  url: rules/ribbiot-rules.yml
- group: design
  href: https://artifacts.apis.io/ribbiot/json-ld/ribbiot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ribbiot-context.jsonld
- group: design
  href: https://artifacts.apis.io/ribbiot/vocabulary/ribbiot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ribbiot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ribbiot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ribbiot/data-model/ribbiot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ribbiot-data-model.yml
- group: design
  href: https://artifacts.apis.io/ribbiot/errors/ribbiot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ribbiot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ribbiot/conformance/ribbiot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ribbiot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ribbiot/llms/ribbiot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ribbiot-llms.txt
- group: other
  href: https://artifacts.apis.io/ribbiot/hosts/ribbiot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ribbiot-hosts.yml
- group: other
  href: https://artifacts.apis.io/ribbiot/vendors/ribbiot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ribbiot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ribbiot.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ribbiot.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ribbiot.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ribbiot.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.ribbiot.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ribbiot.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ribbiot
- group: auth
  href: https://artifacts.apis.io/ribbiot/authentication/ribbiot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ribbiot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ribbiot/security/ribbiot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ribbiot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ribbiot.com/
created: '2026-12-20'
description: Ribbiot provides an AI‑native operating system for specialty trades, enabling equipment‑centric businesses such as crane services, tower‑crane operations, and industrial turnaround to manage people, equipment, jobs, and documents in a unified platform. The solution offers modules for scheduling, dispatch, custom forms, payroll, and integrations via a public API, helping trade companies digitize workflows, improve safety, and increase operational efficiency.
image: https://cdn.prod.website-files.com/6ae8829727842ae283c2c3ee/6af81840a30a0a2c6894cf33_Open%20Graph%20Preview%20-%20Ribbiot.png
json_schemas:
- name: Customer
  property_count: 16
  slug: ribbiot-customer
- name: CustomerWrite
  property_count: 12
  slug: ribbiot-customer-write
- name: Job
  property_count: 22
  slug: ribbiot-job
- name: User
  property_count: 14
  slug: ribbiot-user
- name: UserWrite
  property_count: 11
  slug: ribbiot-user-write
- name: VendorWrite
  property_count: 8
  slug: ribbiot-vendor-write
jsonld:
- class_count: 15
  name: Ribbiot Context
  property_count: 55
  slug: ribbiot-context
layout: provider
modified: '2026-12-20'
name: Ribbiot
nav: Providers
network: true
overview: 'Ribbiot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Changelog API, Customers API, Health API, and 6 more. Tagged areas include Specialty Trades, Equipment Management, Job Scheduling, Field Operations, and Mobile App.


  The Ribbiot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ribbiot''s developer surface includes pricing, getting-started guide, engineering blog, documentation, authentication, and 17 more developer resources.'
plans:
- name: Ribbiot Plans Pricing
  plan_count: 1
  slug: ribbiot-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Ribbiot API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 5
  slug: ribbiot-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 45.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.0
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Ribbiot Authentication
  slug: ribbiot-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ribbiot Domain Security
  slug: ribbiot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: ribbiot-create-or-update-customer
  slug: ribbiot-create-or-update-customer
  url: https://artifacts.apis.io/ribbiot/skills/ribbiot-create-or-update-customer.md
slug: ribbiot
tags:
- Specialty Trades
- Equipment Management
- Job Scheduling
- Field Operations
- Mobile App
- AI Platform
website: https://www.ribbiot.com/
---
