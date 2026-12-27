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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: EditClips.online Agentic Access
  operation_count: 16
  slug: editclips-online-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://editclips.online/api/v1
  baseurl_source: declared
  description: Check your credit balance
  name: EditClips.online Balance API
  slug: editclips-online-balance-api
- baseURL: https://editclips.online/api/v1
  baseurl_source: declared
  description: Create, poll, list, and cancel processing jobs
  name: EditClips.online Jobs API
  slug: editclips-online-jobs-api
- baseURL: https://editclips.online/api/v1
  baseurl_source: declared
  description: Discover available processing tools
  name: EditClips.online Tools API
  slug: editclips-online-tools-api
artifact_total: 17
asyncapis:
- description: ''
  name: Editclips Online Webhooks
  slug: editclips-online-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/editclips-online/agentic-access/editclips-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/editclips-online-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/editclips-online/plans/editclips-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/editclips-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/editclips-online/rules/editclips-online-rules.yml
  title: ''
  type: Spectral
  url: rules/editclips-online-rules.yml
- group: design
  href: https://artifacts.apis.io/editclips-online/json-ld/editclips-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/editclips-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/editclips-online/vocabulary/editclips-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/editclips-online-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/editclips-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/editclips-online/asyncapi/editclips-online-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/editclips-online-webhooks.yml
- group: design
  href: https://artifacts.apis.io/editclips-online/data-model/editclips-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/editclips-online-data-model.yml
- group: auth
  href: https://artifacts.apis.io/editclips-online/authentication/editclips-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/editclips-online-authentication.yml
- group: design
  href: https://artifacts.apis.io/editclips-online/errors/editclips-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/editclips-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/editclips-online/conformance/editclips-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/editclips-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/editclips-online/llms/editclips-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/editclips-online-llms.txt
- group: other
  href: https://artifacts.apis.io/editclips-online/hosts/editclips-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/editclips-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/editclips-online/vendors/editclips-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/editclips-online-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bernisnukic
- group: start
  title: ''
  type: DeveloperPortal
  url: https://editclips.online/dashboard/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://editclips.online/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://editclips.online/docs/guides/mcp
- group: auth
  href: https://artifacts.apis.io/editclips-online/security/editclips-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/editclips-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://editclips.online/
- group: docs
  title: ''
  type: Documentation
  url: https://editclips.online/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://editclips.online/pricing
- group: company
  title: ''
  type: Blog
  url: https://editclips.online/blog
- group: docs
  title: ''
  type: APIReference
  url: https://editclips.online/docs
- group: start
  title: ''
  type: SignUp
  url: https://editclips.online/business
- group: commercial
  title: ''
  type: TermsOfService
  url: https://editclips.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://editclips.online/privacy
created: '2026-11-06'
description: EditClips.online provides free browser‑based video, audio, image, GIF, and PDF editing tools that run locally via WebAssembly. It also offers AI‑powered enhancements on its own GPU servers with free trial credits and paid plans. The service includes a REST API for business customers, GDPR‑grade zero‑retention, and self‑serve pricing starting at $5.99/month.
image: https://editclips.online/og.png
json_schemas:
- name: Balance
  property_count: 2
  slug: editclips-online-balance
- name: CreateJobRequest
  property_count: 8
  slug: editclips-online-create-job-request
- name: JobCreated
  property_count: 7
  slug: editclips-online-job-created
- name: Job
  property_count: 14
  slug: editclips-online-job
- name: JobSummary
  property_count: 12
  slug: editclips-online-job-summary
- name: Tool
  property_count: 8
  slug: editclips-online-tool
jsonld:
- class_count: 10
  name: Editclips Online Context
  property_count: 55
  slug: editclips-online-context
layout: provider
modified: '2026-11-06'
name: EditClips.online
nav: Providers
network: true
overview: 'EditClips.online publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Balance API, Jobs API, and Tools API. Tagged areas include Video Editing, Audio Editing, Image Editing, AI Tools, and Browser-Based.


  The EditClips.online catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  EditClips.online''s developer surface includes authentication, changelog, getting-started guide, documentation, pricing, engineering blog, API reference, and 20 more developer resources.'
plans:
- name: EditClips.online Plans Pricing
  plan_count: 4
  slug: editclips-online-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: EditClips.online API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: editclips-online-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.8
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EditClips.online Authentication
  slug: editclips-online-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EditClips.online Domain Security
  slug: editclips-online-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: editclips-online-create-and-complete-job
  slug: editclips-online-create-and-complete-job
  url: https://artifacts.apis.io/editclips-online/skills/editclips-online-create-and-complete-job.md
slug: editclips-online
tags:
- Video Editing
- Audio Editing
- Image Editing
- AI Tools
- Browser-Based
- Privacy
- Media Processing
website: https://editclips.online/
---
