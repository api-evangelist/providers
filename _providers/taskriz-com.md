---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    pagination_ratio: na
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.taskriz.com
  baseurl_source: declared
  description: 'Taskriz API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Taskriz API
  slug: taskriz-com-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/taskriz-com/plans/taskriz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taskriz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taskriz-com/rules/taskriz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taskriz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taskriz-com/json-ld/taskriz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taskriz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/taskriz-com/vocabulary/taskriz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taskriz-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taskriz-com/data-model/taskriz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taskriz-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/taskriz-com/conformance/taskriz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taskriz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taskriz-com/well-known/taskriz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskriz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/taskriz-com/hosts/taskriz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskriz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/taskriz-com/vendors/taskriz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskriz-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taskriz.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.taskriz.com/support/
- group: auth
  title: ''
  type: Security
  url: https://www.taskriz.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.taskriz.com/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taskriz.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.taskriz.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.taskriz.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.taskriz.com/
- group: auth
  href: https://artifacts.apis.io/taskriz-com/security/taskriz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskriz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskriz.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://dev.taskriz.com/mcp
  - status: 401
    url: https://www.taskriz.com/mcp
  - status: 403
    url: https://api.taskriz.com/mcp
  - status: 403
    url: https://taskriz.com/mcp
  - status: 200
    url: https://taskriz.com/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: Taskriz provides a human-in-the-loop platform that connects business software and AI agents with real people to approve, verify, and complete tasks that require human judgment. Built by Appeggio in Australia, it enables secure, private, and branded interactions, ensuring data privacy and trust while automating workflows across enterprises.
image: https://www.taskriz.com/renderers/web/share/share-home.png
json_schemas:
- name: GetV1AttachmentsIdResponse
  property_count: 1
  slug: taskriz-com-get-v1-attachments-id-response
- name: GetV1MeResponse
  property_count: 3
  slug: taskriz-com-get-v1-me-response
- name: PostV1RecallRequest
  property_count: 1
  slug: taskriz-com-post-v1-recall-request
- name: PostV1SendRequest
  property_count: 4
  slug: taskriz-com-post-v1-send-request
- name: PostV1TokenRequest
  property_count: 3
  slug: taskriz-com-post-v1-token-request
- name: PostV1UpdateRequest
  property_count: 1
  slug: taskriz-com-post-v1-update-request
jsonld:
- class_count: 7
  name: Taskriz Com Context
  property_count: 14
  slug: taskriz-com-context
layout: provider
modified: '2026-11-25'
name: Taskriz
nav: Providers
network: true
overview: 'Taskriz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Human-in-the-loop, Business Software, AI Agents, Secure, and Australia.


  The Taskriz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taskriz''s developer surface includes support, pricing, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: Taskriz Plans Pricing
  plan_count: 1
  slug: taskriz-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Taskriz API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: taskriz-com-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Taskriz Domain Security
  slug: taskriz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taskriz-com
tags:
- Human-in-the-loop
- Business Software
- AI Agents
- Secure
- Australia
website: https://taskriz.com/
---
