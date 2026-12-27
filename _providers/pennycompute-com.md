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
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: PennyCompute Agentic Access
  operation_count: 36
  slug: pennycompute-com-agentic-access
  summary_line: 36 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: Who a key or a signed-in person belongs to.
  name: PennyCompute Account API
  slug: pennycompute-com-account-api
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: The prepaid balance, charges and statements.
  name: PennyCompute Billing API
  slug: pennycompute-com-billing-api
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: 'Calls the dashboard at https://app.pennycompute.com makes for a signed-in person: keys, top-ups and the people in the organization. A server API key cannot make them.'
  name: PennyCompute Dashboard API
  slug: pennycompute-com-dashboard-api
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: 'Container images registered for instances. Not offered at present: a start answers 409 no_capacity.'
  name: PennyCompute Images API
  slug: pennycompute-com-images-api
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: 'Your own container image, started by name, reached over HTTP and billed by the running second. Not offered at present: a start answers 409 no_capacity.'
  name: PennyCompute Instances API
  slug: pennycompute-com-instances-api
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: Submit work, follow it and fetch the finished file. https://pennycompute.com/docs/jobs says what every answer means.
  name: PennyCompute Jobs API
  slug: pennycompute-com-jobs-api
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: What is sold now and how busy each service is.
  name: PennyCompute Services API
  slug: pennycompute-com-services-api
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: Whether the API is up.
  name: PennyCompute Status API
  slug: pennycompute-com-status-api
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: Host a source file or a complete Remotion bundle for a job. Any public link works in a job input without an upload.
  name: PennyCompute Uploads API
  slug: pennycompute-com-uploads-api
- baseURL: https://api.pennycompute.com
  baseurl_source: declared
  description: Be told when a job reaches a final state.
  name: PennyCompute Webhooks API
  slug: pennycompute-com-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Pennycompute Com Webhooks
  slug: pennycompute-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pennycompute-com/capabilities/pennycompute-com-capability-edges.yml
  title: PennyCompute Business Capability Map
  type: CapabilityMap
  url: capabilities/pennycompute-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pennycompute-com/agentic-access/pennycompute-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pennycompute-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pennycompute-com/plans/pennycompute-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pennycompute-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pennycompute-com/rules/pennycompute-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pennycompute-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pennycompute-com/json-ld/pennycompute-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pennycompute-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pennycompute-com/vocabulary/pennycompute-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pennycompute-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pennycompute-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pennycompute-com/asyncapi/pennycompute-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pennycompute-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pennycompute-com/data-model/pennycompute-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pennycompute-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pennycompute-com/conventions/pennycompute-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pennycompute-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pennycompute-com/conventions/pennycompute-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pennycompute-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pennycompute-com/errors/pennycompute-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pennycompute-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pennycompute-com/conformance/pennycompute-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pennycompute-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/pennycompute-com/hosts/pennycompute-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pennycompute-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pennycompute-com/vendors/pennycompute-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pennycompute-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pennycompute.com/status
- group: build
  title: ''
  type: SDKs
  url: https://pennycompute.com/sdk/v1.mjs
- group: company
  title: ''
  type: Newsroom
  url: https://pennycompute.com/media/point-reyes-reference.jpg
- group: docs
  title: ''
  type: APIReference
  url: https://pennycompute.com/docs/api
- group: auth
  href: https://artifacts.apis.io/pennycompute-com/authentication/pennycompute-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pennycompute-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pennycompute-com/security/pennycompute-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pennycompute-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pennycompute.com
- group: docs
  title: ''
  type: Documentation
  url: https://pennycompute.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pennycompute.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.pennycompute.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pennycompute.com/billing-terms
created: '2026-11-22'
description: PennyCompute provides video generation and cloud rendering APIs that allow developers to create, edit, and deliver video content programmatically. Users can generate clips from text prompts, transcode, stitch, mix audio, add subtitles, and export timelines using FFmpeg-powered services. The platform offers a dashboard for managing API keys, pricing details per minute or per render, and supports various models like MiniMax H3. It targets media creators, developers, and enterprises needing scalable video processing in the cloud.
image: https://pennycompute.com/media/social.jpg
json_schemas:
- name: EstimateRequest
  property_count: 3
  slug: pennycompute-com-estimate-request
- name: Estimate
  property_count: 10
  slug: pennycompute-com-estimate
- name: Instance
  property_count: 22
  slug: pennycompute-com-instance
- name: InstanceStart
  property_count: 11
  slug: pennycompute-com-instance-start
- name: Job
  property_count: 15
  slug: pennycompute-com-job
- name: Specification
  property_count: 6
  slug: pennycompute-com-specification
jsonld:
- class_count: 29
  name: Pennycompute Com Context
  property_count: 164
  slug: pennycompute-com-context
layout: provider
modified: '2026-11-22'
name: PennyCompute
nav: Providers
network: true
overview: 'PennyCompute publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Billing API, Dashboard API, and 7 more. Tagged areas include Company, Video, Cloud Rendering, and Media Processing.


  The PennyCompute catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PennyCompute''s developer surface includes API reference, authentication, documentation, pricing, and 22 more developer resources.'
plans:
- name: PennyCompute Plans Pricing
  plan_count: 10
  slug: pennycompute-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: PennyCompute API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 6
  slug: pennycompute-com-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.91
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 45.9
    discoverability: 58.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PennyCompute Authentication
  slug: pennycompute-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PennyCompute Domain Security
  slug: pennycompute-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: pennycompute-com-images-workflow
  slug: pennycompute-com-images-workflow
  url: https://artifacts.apis.io/pennycompute-com/skills/pennycompute-com-images-workflow.md
- name: pennycompute-com-manage-organization-members
  slug: pennycompute-com-manage-organization-members
  url: https://artifacts.apis.io/pennycompute-com/skills/pennycompute-com-manage-organization-members.md
- name: pennycompute-com-manage-webhook-endpoints
  slug: pennycompute-com-manage-webhook-endpoints
  url: https://artifacts.apis.io/pennycompute-com/skills/pennycompute-com-manage-webhook-endpoints.md
- name: pennycompute-com-start-and-destroy-instance
  slug: pennycompute-com-start-and-destroy-instance
  url: https://artifacts.apis.io/pennycompute-com/skills/pennycompute-com-start-and-destroy-instance.md
- name: pennycompute-com-submit-and-monitor-job
  slug: pennycompute-com-submit-and-monitor-job
  url: https://artifacts.apis.io/pennycompute-com/skills/pennycompute-com-submit-and-monitor-job.md
slug: pennycompute-com
tags:
- Company
- Video
- Cloud Rendering
- Media Processing
website: https://pennycompute.com
---
