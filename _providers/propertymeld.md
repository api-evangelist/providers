---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Propertymeld Agentic Access
  operation_count: 94
  slug: propertymeld-agentic-access
  summary_line: 94 operations · 48 acting
api_count: 1
apis:
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The check_token API from Propertymeld, for check_token.
  name: Propertymeld Check Token API
  slug: propertymeld-check-token-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The estimates API from Propertymeld, for estimates.
  name: Propertymeld Estimates API
  slug: propertymeld-estimates-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The expenditure API from Propertymeld, for expenditure.
  name: Propertymeld Expenditure API
  slug: propertymeld-expenditure-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The file API from Propertymeld, for file.
  name: Propertymeld File API
  slug: propertymeld-file-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The invoice API from Propertymeld, for invoice.
  name: Propertymeld Invoice API
  slug: propertymeld-invoice-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The management_agent API from Propertymeld, for management_agent.
  name: Propertymeld Management Agent API
  slug: propertymeld-management-agent-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The management API from Propertymeld, for management.
  name: Propertymeld Management API
  slug: propertymeld-management-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The meld API from Propertymeld, for meld.
  name: Propertymeld Meld API
  slug: propertymeld-meld-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The oauth API from Propertymeld, for oauth.
  name: Propertymeld OAuth API
  slug: propertymeld-oauth-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The owner API from Propertymeld, for owner.
  name: Propertymeld Owner API
  slug: propertymeld-owner-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The ping API from Propertymeld, for ping.
  name: Propertymeld Ping API
  slug: propertymeld-ping-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The project API from Propertymeld, for project.
  name: Propertymeld Project API
  slug: propertymeld-project-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The property API from Propertymeld, for property.
  name: Propertymeld Property API
  slug: propertymeld-property-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The property_group API from Propertymeld, for property_group.
  name: Propertymeld Property Group API
  slug: propertymeld-property-group-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The resident API from Propertymeld, for resident.
  name: Propertymeld Resident API
  slug: propertymeld-resident-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The schema API from Propertymeld, for schema.
  name: Propertymeld Schema API
  slug: propertymeld-schema-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The tag API from Propertymeld, for tag.
  name: Propertymeld Tag API
  slug: propertymeld-tag-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The unit API from Propertymeld, for unit.
  name: Propertymeld Unit API
  slug: propertymeld-unit-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The vendor API from Propertymeld, for vendor.
  name: Propertymeld Vendor API
  slug: propertymeld-vendor-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The vendor_invite API from Propertymeld, for vendor_invite.
  name: Propertymeld Vendor Invite API
  slug: propertymeld-vendor-invite-api
- baseURL: https://api.propertymeld.com/
  baseurl_source: declared
  description: The work_log API from Propertymeld, for work_log.
  name: Propertymeld Work Log API
  slug: propertymeld-work-log-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/propertymeld/agentic-access/propertymeld-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propertymeld-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/propertymeld/rate-limits/propertymeld-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/propertymeld-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/propertymeld/plans/propertymeld-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propertymeld-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/propertymeld/rules/propertymeld-rules.yml
  title: ''
  type: Spectral
  url: rules/propertymeld-rules.yml
- group: design
  href: https://artifacts.apis.io/propertymeld/json-ld/propertymeld-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/propertymeld-context.jsonld
- group: design
  href: https://artifacts.apis.io/propertymeld/vocabulary/propertymeld-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propertymeld-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propertymeld/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propertymeld/data-model/propertymeld-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propertymeld-data-model.yml
- group: auth
  href: https://artifacts.apis.io/propertymeld/authentication/propertymeld-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propertymeld-authentication.yml
- group: design
  href: https://artifacts.apis.io/propertymeld/conformance/propertymeld-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propertymeld-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propertymeld/llms/propertymeld-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propertymeld-llms.txt
- group: agent
  href: https://artifacts.apis.io/propertymeld/well-known/propertymeld-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propertymeld-well-known.yml
- group: other
  href: https://artifacts.apis.io/propertymeld/hosts/propertymeld-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/propertymeld-hosts.yml
- group: other
  href: https://artifacts.apis.io/propertymeld/vendors/propertymeld-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/propertymeld-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propertymeld.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: http://help.propertymeld.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.propertymeld.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propertymeld.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://propertymeld.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://api.propertymeld.com/login/?next=/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.propertymeld.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://propertymeld.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.propertymeld.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.propertymeld.com/recipes/making-a-first-request
- group: docs
  title: ''
  type: Documentation
  url: https://docs.propertymeld.com/
- group: auth
  href: https://artifacts.apis.io/propertymeld/security/propertymeld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propertymeld-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propertymeld.com
created: '2026-12-20'
description: Property Meld provides property maintenance software that helps property management companies improve operational efficiency, streamline maintenance requests, and reduce costs. Their platform offers tools for work order management, vendor coordination, resident communication, and data-driven insights, enabling landlords and managers to deliver faster, higher-quality service while lowering maintenance expenses.
image: https://propertymeld.com/wp-content/uploads/2024/03/confident-data-driven-lady.jpg
json_schemas:
- name: EstimateAcceptView
  property_count: 20
  slug: propertymeld-estimate-accept-view
- name: EstimateRejectView
  property_count: 21
  slug: propertymeld-estimate-reject-view
- name: MeldSerializerDetail
  property_count: 58
  slug: propertymeld-meld-serializer-detail
- name: PatchedEstimateRejectView
  property_count: 21
  slug: propertymeld-patched-estimate-reject-view
- name: PatchedWriteMeld
  property_count: 60
  slug: propertymeld-patched-write-meld
- name: WriteMeld
  property_count: 60
  slug: propertymeld-write-meld
jsonld:
- class_count: 120
  name: Propertymeld Context
  property_count: 230
  slug: propertymeld-context
layout: provider
modified: '2026-12-20'
name: Propertymeld
nav: Providers
network: true
overview: 'Propertymeld publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Check Token API, Estimates API, Expenditure API, and 18 more. Tagged areas include Property Maintenance, Property Management Software, Artificial Intelligence, Vendor Management, and Resident Experience.


  The Propertymeld catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Propertymeld''s developer surface includes authentication, support, pricing, changelog, engineering blog, API reference, getting-started guide, and 20 more developer resources.'
plans:
- name: Propertymeld Plans Pricing
  plan_count: 2
  slug: propertymeld-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Propertymeld Rate Limits
  slug: propertymeld-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Propertymeld API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 8
  slug: propertymeld-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 47.6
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
      marker_coverage: 100.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Propertymeld Authentication
  slug: propertymeld-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Propertymeld Domain Security
  slug: propertymeld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: propertymeld-owner-create-and-retrieve
  slug: propertymeld-owner-create-and-retrieve
  url: https://artifacts.apis.io/propertymeld/skills/propertymeld-owner-create-and-retrieve.md
- name: propertymeld-unit-create-and-retrieve
  slug: propertymeld-unit-create-and-retrieve
  url: https://artifacts.apis.io/propertymeld/skills/propertymeld-unit-create-and-retrieve.md
slug: propertymeld
tags:
- Property Maintenance
- Property Management Software
- Artificial Intelligence
- Vendor Management
- Resident Experience
- Maintenance Operations
website: https://propertymeld.com
---
