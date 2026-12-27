---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 0
  name: workwing-io Agentic Access
  operation_count: 125
  slug: workwing-io-agentic-access
  summary_line: 125 operations · 66 acting
api_count: 1
apis:
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Assigning resources to jobs
  name: workwing-io Assignments API
  slug: workwing-io-assignments-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Brand configuration (read-only)
  name: workwing-io Brands API
  slug: workwing-io-brands-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: API key introspection, capabilities, and organisation info
  name: workwing-io Context API
  slug: workwing-io-context-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: 'Custom field definitions: the schema (keys, labels, types) for job, customer and resource custom fields. Read them for discovery, create and update them to define the fields an integration fills in. S'
  name: workwing-io Custom Fields API
  slug: workwing-io-custom-fields-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Customers and their notes and attachments
  name: workwing-io Customers API
  slug: workwing-io-customers-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  conformant_ops: 1
  description: Service health check
  name: workwing-io Health API
  slug: workwing-io-health-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Running configured integrations and receiving their callbacks
  name: workwing-io Integrations API
  slug: workwing-io-integrations-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Recurring job schedules (create, lifecycle)
  name: workwing-io Job Schedules API
  slug: workwing-io-job-schedules-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Job status change audit trail (read-only)
  name: workwing-io Job Status History API
  slug: workwing-io-job-status-history-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Job types (read-only). The collection is `job_templates`, and a job's `template_id` points at one.
  name: workwing-io Job types API
  slug: workwing-io-job-types-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Jobs and their notes, parts, attachments, status, and custom fields
  name: workwing-io Jobs API
  slug: workwing-io-jobs-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: GPS traces and job segments (read-only)
  name: workwing-io Location History API
  slug: workwing-io-location-history-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Customer locations and their notes
  name: workwing-io Locations API
  slug: workwing-io-locations-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: OAuth connection management
  name: workwing-io OAuth API
  slug: workwing-io-oauth-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Parts catalogue and brand-specific pricing (read-only)
  name: workwing-io Parts Catalogue API
  slug: workwing-io-parts-catalogue-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: 'Projects: jobs that own a pool of jobs, with their window, crew, and progress. A project is a job, so it is updated with `PATCH /v1/jobs/{jobId}` and crew is added with `POST /v1/jobs/{jobId}/assignme'
  name: workwing-io Projects API
  slug: workwing-io-projects-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Resource groups (read-only)
  name: workwing-io Resource Groups API
  slug: workwing-io-resource-groups-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Resources (your engineers and other field staff) and their notes, skills, attachments, and working hours
  name: workwing-io Resources API
  slug: workwing-io-resources-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Resource scheduling, availability, and conflicts
  name: workwing-io Schedule API
  slug: workwing-io-schedule-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Skill definitions and categories (read-only)
  name: workwing-io Skills API
  slug: workwing-io-skills-api
- baseURL: https://api.workwing.io
  baseurl_source: declared
  description: Bulk operations and multi-step workflows
  name: workwing-io Workflows API
  slug: workwing-io-workflows-api
artifact_total: 29
asyncapis:
- description: ''
  name: Workwing Io Webhooks
  slug: workwing-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/workwing-io/capabilities/workwing-io-capability-edges.yml
  title: workwing-io Business Capability Map
  type: CapabilityMap
  url: capabilities/workwing-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workwing-io/agentic-access/workwing-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workwing-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/workwing-io/plans/workwing-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workwing-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/workwing-io/rules/workwing-io-rules.yml
  title: ''
  type: Spectral
  url: rules/workwing-io-rules.yml
- group: design
  href: https://artifacts.apis.io/workwing-io/vocabulary/workwing-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workwing-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workwing-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workwing-io/asyncapi/workwing-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/workwing-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/workwing-io/conventions/workwing-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/workwing-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/workwing-io/conventions/workwing-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workwing-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/workwing-io/authentication/workwing-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workwing-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/workwing-io/errors/workwing-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workwing-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workwing-io/conformance/workwing-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workwing-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workwing-io/llms/workwing-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workwing-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/workwing-io/well-known/workwing-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workwing-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/workwing-io/hosts/workwing-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workwing-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/workwing-io/vendors/workwing-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workwing-io-vendors.yml
- group: start
  href: https://auth.workwing.io/auth/signup
  title: ''
  type: SignUp
  url: https://auth.workwing.io/auth/signup?utm_source=marketing&utm_medium=website&utm_content=home-hero
- group: auth
  href: https://artifacts.apis.io/workwing-io/security/workwing-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workwing-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.workwing.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.workwing.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.workwing.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.workwing.io/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.workwing.io/getting-started/introduction/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workwing.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workwing.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workwing.io/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.workwing.io/support
- group: commercial
  href: https://artifacts.apis.io/workwing-io/terms/workwing-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workwing-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workwing-io/privacy/workwing-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workwing-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workwing-io/eligibility/workwing-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workwing-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/workwing-io/data-license/workwing-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workwing-io-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.workwing.io/openapi.json
  - status: 401
    url: https://api.workwing.io/mcp
  - status: 200
    url: https://workwing.io/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: WorkWing provides field service management software with an open API, enabling companies to schedule jobs, track work, and integrate with CRM systems. The platform offers mobile apps for technicians, a unified dispatch board, and customizable reporting without per-user fees. It supports free trials and paid plans starting at £79 per month, targeting teams that need coordinated field operations and seamless data flow.
finops:
- has_sources: true
  method: derived
  name: workwing-io Finops
  primary_unit: subscription
  service_category: ''
  slug: workwing-io-finops
  template: false
image: https://www.workwing.io/og-image.png
layout: provider
modified: '2026-10-31'
name: workwing-io
nav: Providers
network: true
overview: 'workwing-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Assignments API, Brands API, Context API, and 18 more. Tagged areas include Field Service Management, Software-as-a-Service, Mobile, and OpenAPI.


  The workwing-io catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  workwing-io''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, pricing, support, and 24 more developer resources.'
plans:
- name: workwing-io Plans Pricing
  plan_count: 4
  slug: workwing-io-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: workwing-io API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 2
  slug: workwing-io-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 52.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.46
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 55.4
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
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
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: workwing-io Authentication
  slug: workwing-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: workwing-io Domain Security
  slug: workwing-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: workwing-io-getting-started
  url: https://artifacts.apis.io/workwing-io/skills/workwing-io-getting-started.md
slug: workwing-io
tags:
- Field Service Management
- Software-as-a-Service
- Mobile
- OpenAPI
website: https://www.workwing.io/
---
