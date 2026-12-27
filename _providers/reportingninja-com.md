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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 1
  name: Reporting Ninja Agentic Access
  operation_count: 83
  slug: reportingninja-com-agentic-access
  summary_line: 83 operations · 55 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Read the brands a report can be printed with.
  name: Reporting Ninja Brand Templates API
  slug: reportingninja-com-brand-templates-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Read the metrics the account defined itself, of the three kinds the product has.
  name: Reporting Ninja Calculated Metrics API
  slug: reportingninja-com-calculated-metrics-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Read the ceilings, vocabularies and guarantees this version of the API publishes.
  name: Reporting Ninja Capabilities API
  slug: reportingninja-com-capabilities-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Browse the published templates a report can be created from.
  name: Reporting Ninja Catalog API
  slug: reportingninja-com-catalog-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: List the consumer's authorized connections (e.g. Meta accounts) per integration.
  name: Reporting Ninja Connections API
  slug: reportingninja-com-connections-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Read the email templates a scheduled delivery can be sent with.
  name: Reporting Ninja Email Templates API
  slug: reportingninja-com-email-templates-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: List the dimensions and metrics available for a given connection.
  name: Reporting Ninja Fields API
  slug: reportingninja-com-fields-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Read the saved filters of the account and the conditions each one carries.
  name: Reporting Ninja Filters API
  slug: reportingninja-com-filters-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: List available integrations and inspect their data views, settings and filter catalog.
  name: Reporting Ninja Integrations API
  slug: reportingninja-com-integrations-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Read the language files a report can be printed with.
  name: Reporting Ninja Language Files API
  slug: reportingninja-com-language-files-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Manage what each client user sees in the client portal.
  name: Reporting Ninja Portal Views API
  slug: reportingninja-com-portal-views-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Execute data queries synchronously or asynchronously.
  name: Reporting Ninja Query API
  slug: reportingninja-com-query-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Create, read, extend and delete the reports and templates of the account.
  name: Reporting Ninja Reports API
  slug: reportingninja-com-reports-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Manage the scheduled deliveries of a report by email.
  name: Reporting Ninja Schedules API
  slug: reportingninja-com-schedules-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Remove a section of a report with the widgets it holds.
  name: Reporting Ninja Sections API
  slug: reportingninja-com-sections-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: The PDF a report files away, asked for by hand or taken with a scheduled delivery.
  name: Reporting Ninja Snapshots API
  slug: reportingninja-com-snapshots-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Manage the client users of the account.
  name: Reporting Ninja Users API
  slug: reportingninja-com-users-api
- baseURL: https://api.reportingninja.com/v1
  baseurl_source: declared
  description: Read, add, rewrite, restore and remove the widgets of a section of a report.
  name: Reporting Ninja Widgets API
  slug: reportingninja-com-widgets-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/reportingninja-com/capabilities/reportingninja-com-capability-edges.yml
  title: Reporting Ninja Business Capability Map
  type: CapabilityMap
  url: capabilities/reportingninja-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reportingninja-com/agentic-access/reportingninja-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reportingninja-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reportingninja-com/plans/reportingninja-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reportingninja-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reportingninja-com/rules/reportingninja-com-rules.yml
  title: ''
  type: Spectral
  url: rules/reportingninja-com-rules.yml
- group: design
  href: https://artifacts.apis.io/reportingninja-com/json-ld/reportingninja-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reportingninja-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/reportingninja-com/vocabulary/reportingninja-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reportingninja-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reportingninja-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reportingninja-com/data-model/reportingninja-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reportingninja-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/reportingninja-com/conventions/reportingninja-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reportingninja-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/reportingninja-com/conventions/reportingninja-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reportingninja-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/reportingninja-com/errors/reportingninja-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reportingninja-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reportingninja-com/conformance/reportingninja-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reportingninja-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/reportingninja-com/hosts/reportingninja-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reportingninja-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reportingninja-com/vendors/reportingninja-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reportingninja-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reportingninja-com/authentication/reportingninja-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reportingninja-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reportingninja-com/security/reportingninja-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reportingninja-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reportingninja.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.reportingninja.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.reportingninja.com/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.reportingninja.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.reportingninja.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reportingninja.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reportingninja.com/privacy
created: '2026-11-23'
description: Reporting Ninja provides AI‑enhanced, client‑ready marketing reports that integrate data from platforms like Google Analytics, Meta Ads, Google Ads, and many others. Users can build reports via a visual builder, AI assistants such as Claude and ChatGPT, or custom templates, then share, schedule, or white‑label them for clients. The platform offers integrations, a REST API, and a marketing‑focused MCP connector, targeting agencies, freelancers, and in‑house teams.
image: https://cdn.prod.website-files.com/65bd4cd0ea7dc98c1244670e/6ac3f1e53397d425488f0371_og-home-en.jpg
json_schemas:
- name: BrandTemplatesCreateRequest
  property_count: 53
  slug: reportingninja-com-brand-templates-create-request
- name: BrandTemplatesUpdateRequest
  property_count: 53
  slug: reportingninja-com-brand-templates-update-request
- name: CalculatedMetricsCreateRequest
  property_count: 18
  slug: reportingninja-com-calculated-metrics-create-request
- name: CalculatedMetricsUpdateRequest
  property_count: 18
  slug: reportingninja-com-calculated-metrics-update-request
- name: ReportsUpdateRequest
  property_count: 21
  slug: reportingninja-com-reports-update-request
- name: SchedulesUpdateRequest
  property_count: 25
  slug: reportingninja-com-schedules-update-request
jsonld:
- class_count: 120
  name: Reportingninja Com Context
  property_count: 269
  slug: reportingninja-com-context
layout: provider
modified: '2026-11-23'
name: Reporting Ninja
nav: Providers
network: true
overview: 'Reporting Ninja publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Brand Templates API, Calculated Metrics API, Capabilities API, and 15 more. Tagged areas include Marketing Reporting, AI reporting, Data Integration, White Label, and Client Portal.


  The Reporting Ninja catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reporting Ninja''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: Reporting Ninja Plans Pricing
  plan_count: 5
  slug: reportingninja-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Reporting Ninja API Rules
  rule_count: 69
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 9
  slug: reportingninja-com-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 45.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Reporting Ninja Authentication
  slug: reportingninja-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reporting Ninja Domain Security
  slug: reportingninja-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: reporting
  slug: reportingninja-com-reporting
  url: https://artifacts.apis.io/reportingninja-com/skills/reportingninja-com-reporting.md
slug: reportingninja-com
tags:
- Marketing Reporting
- AI reporting
- Data Integration
- White Label
- Client Portal
- Cross‑channel reporting
website: https://reportingninja.com/
---
