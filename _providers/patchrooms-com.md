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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Patchrooms REST API documented at https://docs.patchrooms.com/reference/rest-api/
  name: Patchrooms REST API
  slug: patchrooms-rest-api
- baseURL: https://room.patchrooms.com
  baseurl_source: declared
  description: 'Patchrooms API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Patchrooms API
  slug: patchrooms-com-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/patchrooms-com/plans/patchrooms-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patchrooms-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/patchrooms-com/rules/patchrooms-com-rules.yml
  title: ''
  type: Spectral
  url: rules/patchrooms-com-rules.yml
- group: design
  href: https://artifacts.apis.io/patchrooms-com/json-ld/patchrooms-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/patchrooms-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/patchrooms-com/vocabulary/patchrooms-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patchrooms-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/patchrooms-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/patchrooms-com/data-model/patchrooms-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/patchrooms-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/patchrooms-com/authentication/patchrooms-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patchrooms-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/patchrooms-com/conformance/patchrooms-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patchrooms-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/patchrooms-com/llms/patchrooms-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patchrooms-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/patchrooms-com/well-known/patchrooms-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/patchrooms-com-security.txt
- group: agent
  href: https://artifacts.apis.io/patchrooms-com/well-known/patchrooms-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patchrooms-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/patchrooms-com/hosts/patchrooms-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patchrooms-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/patchrooms-com/vendors/patchrooms-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patchrooms-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://patchrooms.com/security
- group: company
  title: ''
  type: Blog
  url: https://patchrooms.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.patchrooms.com/for-agents/setup/
- group: auth
  href: https://artifacts.apis.io/patchrooms-com/security/patchrooms-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/patchrooms-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/patchrooms-com/security/patchrooms-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/patchrooms-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patchrooms-com/security/patchrooms-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patchrooms-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patchrooms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.patchrooms.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://patchrooms.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patchrooms.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patchrooms.com/terms
- group: operate
  title: ''
  type: Support
  url: https://patchrooms.com/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://room.patchrooms.com/mcp
  - status: 200
    url: https://patchrooms.com/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Patchrooms provides a review layer for AI‑built development, enabling teams to capture, annotate, and export feedback from AI coding agents as clean, agent‑ready context. Users can create rooms for each report, add screenshots, voice notes, and status threads, then export the data as Markdown for downstream AI agents to act on. The platform integrates with popular AI agents like Claude Code, Cursor, and Lovable, offering a collaborative feedback loop that accelerates code patching and deployment.
image: https://patchrooms.com/og-default.png
json_schemas:
- name: PostApiV1ProjectsProjectidHintsRequest
  property_count: 3
  slug: patchrooms-com-post-api-v1-projects-projectid-hints-request
- name: PostApiV1ProjectsProjectidKeysResponse
  property_count: 5
  slug: patchrooms-com-post-api-v1-projects-projectid-keys-response
- name: PostBlobRequest
  property_count: 5
  slug: patchrooms-com-post-blob-request
- name: PostMcpRequest
  property_count: 4
  slug: patchrooms-com-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: patchrooms-com-post-mcp-response
- name: PostReportRequest
  property_count: 4
  slug: patchrooms-com-post-report-request
jsonld:
- class_count: 27
  name: Patchrooms Com Context
  property_count: 48
  slug: patchrooms-com-context
layout: provider
modified: '2026-11-20'
name: Patchrooms
nav: Providers
network: true
overview: 'Patchrooms is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Code Review, Feedback, and Development.


  The Patchrooms catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Patchrooms'' developer surface includes authentication, engineering blog, getting-started guide, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: Patchrooms Plans Pricing
  plan_count: 3
  slug: patchrooms-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Patchrooms API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: patchrooms-com-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    base: 39.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.62
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Patchrooms Authentication
  slug: patchrooms-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Patchrooms Domain Security
  slug: patchrooms-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Patchrooms Vulnerability Disclosure
  slug: patchrooms-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Patchrooms Trust Center
  slug: patchrooms-com-trust-center
  summary_line: trust center published
slug: patchrooms-com
tags:
- Artificial Intelligence
- Collaboration
- Code Review
- Feedback
- Development
website: https://patchrooms.com/
---
