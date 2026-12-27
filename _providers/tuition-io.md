---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tuition.io API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Tuition.io API
  slug: tuition-io-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/tuition-io/rules/tuition-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tuition-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tuition-io/json-ld/tuition-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tuition-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tuition-io/vocabulary/tuition-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tuition-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tuition-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tuition-io/data-model/tuition-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tuition-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/tuition-io/conventions/tuition-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tuition-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tuition-io/authentication/tuition-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tuition-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/tuition-io/lifecycle/tuition-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tuition-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tuition-io/lifecycle/tuition-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tuition-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tuition-io/errors/tuition-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tuition-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tuition-io/conformance/tuition-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tuition-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tuition-io/llms/tuition-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tuition-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tuition-io/well-known/tuition-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tuition-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tuition-io/hosts/tuition-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tuition-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/tuition-io/integrations/tuition-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tuition-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tuition-io/vendors/tuition-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tuition-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.tuition.io/media
- group: other
  title: ''
  type: Leadership
  url: https://www.tuition.io/about/leadership
- group: auth
  href: https://artifacts.apis.io/tuition-io/security/tuition-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuition-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tuition.io
- group: company
  title: ''
  type: About
  url: https://www.tuition.io/about
- group: operate
  title: ''
  type: Contact
  url: https://www.tuition.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.tuition.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.tuition.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tuition.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tuition.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tuition.io/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tuitionio
- group: docs
  title: ''
  type: Documentation
  url: https://tuitionio.github.io/api-docs/
created: '2026-12-24'
description: Tuition.io is an employer-sponsored education assistance and student loan benefits platform headquartered in San Mateo, California. Its modular suite covers tuition assistance administration (IRS Section 127 and Section 132), the CourseCa$h direct-pay virtual card for approved coursework, 1:1 education mentorship, an open learning partner network with pre-negotiated tuition discounts, student loan repayment assistance, SECURE 2.0 retirement matching on qualified student loan payments, Public Service Loan Forgiveness (PSLF) automation, Employment Loan Forgiveness (ELF / LRAP) under IRS Section 108(f), and 1:1 financial wellness coaching for employees of enterprise employers across healthcare, education, retail and government sectors.
image: https://www.tuition.io/hubfs/tuition.io-default-image.png
json_schemas:
- name: GetCompaniesResponse
  property_count: 2
  slug: tuition-io-get-companies-response
- name: GetEmployeesResponse
  property_count: 2
  slug: tuition-io-get-employees-response
- name: GetWorkspacesIdResponse
  property_count: 3
  slug: tuition-io-get-workspaces-id-response
- name: GetWorkspacesResponse
  property_count: 2
  slug: tuition-io-get-workspaces-response
- name: PostCompaniesCompanieidResponse
  property_count: 2
  slug: tuition-io-post-companies-companieid-response
- name: PostWorkspacesResponse
  property_count: 3
  slug: tuition-io-post-workspaces-response
jsonld:
- class_count: 6
  name: Tuition Io Context
  property_count: 5
  slug: tuition-io-context
layout: provider
modified: '2026-12-25'
name: Tuition.io
nav: Providers
network: true
overview: 'Tuition.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Employer Benefits, Student Loan Repayment, Tuition Assistance, Financial Wellness, and PSLF.


  The Tuition.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tuition.io''s developer surface includes authentication, engineering blog, support, documentation, and 25 more developer resources.'
plans:
- name: Tuition.io Plans Pricing
  plan_count: 0
  slug: tuition-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Tuition.io Rate Limits
  slug: tuition-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Tuition.io API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: tuition-io-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.48
  coverage:
    artifact_dirs: 30
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 25.2
    developer_ergonomics: 29.7
    discoverability: 67.9
    operational_transparency: 26.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tuition.io Authentication
  slug: tuition-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tuition.io Domain Security
  slug: tuition-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: browse-companies-and-employees
  slug: tuition-io-browse-companies-and-employees
  url: https://artifacts.apis.io/tuition-io/skills/tuition-io-browse-companies-and-employees.md
- name: manage-a-workspace
  slug: tuition-io-manage-a-workspace
  url: https://artifacts.apis.io/tuition-io/skills/tuition-io-manage-a-workspace.md
slug: tuition-io
tags:
- Employer Benefits
- Student Loan Repayment
- Tuition Assistance
- Financial Wellness
- PSLF
- SECURE 2.0
- Education
- HR Technology
website: https://tuition.io
---
