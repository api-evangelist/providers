---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://aic-partners.humanly.io
  baseurl_source: declared
  description: Partner REST API for Humanly's AI interview and recruiting platform, covering interviews, questions, candidates and their profiles, notes and attachments, conversations and messages, jobs, job familie
  name: Humanly Gather API
  slug: gather-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/humanly/rate-limits/humanly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/humanly-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/humanly/rules/humanly-rules.yml
  title: ''
  type: Spectral
  url: rules/humanly-rules.yml
- group: design
  href: https://artifacts.apis.io/humanly/json-ld/humanly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/humanly-context.jsonld
- group: design
  href: https://artifacts.apis.io/humanly/vocabulary/humanly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humanly-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/humanly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/humanly/data-model/humanly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humanly-data-model.yml
- group: operate
  href: https://artifacts.apis.io/humanly/changelog/humanly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/humanly-changelog.yml
- group: design
  href: https://artifacts.apis.io/humanly/conventions/humanly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/humanly-conventions.yml
- group: design
  href: https://artifacts.apis.io/humanly/conventions/humanly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/humanly-conventions.yml
- group: start
  href: https://artifacts.apis.io/humanly/sandbox/humanly-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/humanly-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/humanly/authentication/humanly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humanly-authentication.yml
- group: operate
  href: https://artifacts.apis.io/humanly/lifecycle/humanly-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/humanly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humanly/lifecycle/humanly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/humanly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humanly/errors/humanly-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/humanly-error-codes.yml
- group: design
  href: https://artifacts.apis.io/humanly/errors/humanly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humanly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/humanly/conformance/humanly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humanly-conformance.yml
- group: other
  href: https://artifacts.apis.io/humanly/overlays/humanly-gather-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humanly-gather-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/humanly/llms/humanly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanly-llms.txt
- group: other
  href: https://artifacts.apis.io/humanly/a2a/humanly-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/humanly-a2a.yml
- group: agent
  href: https://artifacts.apis.io/humanly/well-known/humanly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanly-well-known.yml
- group: other
  href: https://artifacts.apis.io/humanly/hosts/humanly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanly-hosts.yml
- group: build
  href: https://artifacts.apis.io/humanly/integrations/humanly-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/humanly-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/humanly/vendors/humanly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanly-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.humanly.io/
- group: auth
  href: https://artifacts.apis.io/humanly/security/humanly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanly-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.humanly.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.humanly.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.humanly.io/api-reference/questions
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.humanly.io/getting-started/overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.humanly.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.humanly.io/blog
- group: start
  title: ''
  type: Login
  url: https://app.humanly.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humanly.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humanly.io/legal/privacy-policy
- group: company
  title: ''
  type: AboutUs
  url: https://www.humanly.io/about
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.humanly.io/llms.txt
created: '2026-12-16'
description: Humanly is an AI recruiting platform for high-volume hiring. It automates candidate sourcing, screening, interview scheduling and AI-led interviews, and offers an AI recruiter, AI notetaker, an ATS and a recruiting CRM for employers in retail, healthcare, restaurants, finance and other hourly-workforce industries. Its Gather API (docs.humanly.io) lets partners manage interviews, questions, candidates, conversations, jobs, workflows and webhooks programmatically. Backed by Y Combinator.
image: https://cdn.sanity.io/images/pm8sh1r9/production/3b372edf9ccd9b38ce7d72399e0f56d97bfa84e0-2932x2083.png?fm=webp&q=100&fit=crop
json_schemas:
- name: DeleteQsiGatherJobsIdResponse
  property_count: 2
  slug: humanly-delete-qsi-gather-jobs-id-response
- name: GetQsiGatherJobsIdResponse
  property_count: 2
  slug: humanly-get-qsi-gather-jobs-id-response
- name: GetQsiGatherJobsResponse
  property_count: 2
  slug: humanly-get-qsi-gather-jobs-response
- name: GetQsiGatherWorkflowResourcesResponse
  property_count: 1
  slug: humanly-get-qsi-gather-workflow-resources-response
- name: PatchQsiGatherJobsIdResponse
  property_count: 2
  slug: humanly-patch-qsi-gather-jobs-id-response
- name: PostQsiGatherJobsIdUnarchiveResponse
  property_count: 2
  slug: humanly-post-qsi-gather-jobs-id-unarchive-response
jsonld:
- class_count: 104
  name: Humanly Context
  property_count: 92
  slug: humanly-context
layout: provider
modified: '2026-12-16'
name: Humanly
nav: Providers
network: true
overview: 'Humanly is listed with 1 API on the [APIs.io](https://apis.io/) network: Gather API. Tagged areas include Company, Recruiting, Hiring, Human Resources, and Artificial Intelligence.


  The Humanly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Humanly''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 29 more developer resources.'
plans:
- name: Humanly Plans Pricing
  plan_count: 0
  slug: humanly-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 14
  name: Humanly Rate Limits
  slug: humanly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Humanly API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 4
  slug: humanly-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 18.8
      score: 20.3
      weight: 0.15
    base: 43.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.36
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -9.1
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Humanly Authentication
  slug: humanly-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Humanly Domain Security
  slug: humanly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: humanly-create-ai-interview
  slug: humanly-create-ai-interview
  url: https://artifacts.apis.io/humanly/skills/humanly-create-ai-interview.md
- name: humanly-job-workflow-invite
  slug: humanly-job-workflow-invite
  url: https://artifacts.apis.io/humanly/skills/humanly-job-workflow-invite.md
- name: humanly-manage-candidate
  slug: humanly-manage-candidate
  url: https://artifacts.apis.io/humanly/skills/humanly-manage-candidate.md
slug: humanly
tags:
- Company
- Recruiting
- Hiring
- Human Resources
- Artificial Intelligence
- Interviews
- Candidate Screening
website: https://www.humanly.io/
---
