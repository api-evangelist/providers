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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Video Background Remover Agentic Access
  operation_count: 8
  slug: videobackgroundremover-ai-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://videobackgroundremover.ai
  baseurl_source: declared
  description: The Jobs API from Video Background Remover — 6 operation(s) for jobs.
  name: Video Background Remover Jobs API
  slug: videobackgroundremover-ai-jobs-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/videobackgroundremover-ai/agentic-access/videobackgroundremover-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/videobackgroundremover-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/videobackgroundremover-ai/plans/videobackgroundremover-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/videobackgroundremover-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/videobackgroundremover-ai/rules/videobackgroundremover-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/videobackgroundremover-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/videobackgroundremover-ai/json-ld/videobackgroundremover-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/videobackgroundremover-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/videobackgroundremover-ai/vocabulary/videobackgroundremover-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/videobackgroundremover-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/videobackgroundremover-ai/data-model/videobackgroundremover-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/videobackgroundremover-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/videobackgroundremover-ai/errors/videobackgroundremover-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/videobackgroundremover-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/videobackgroundremover-ai/conformance/videobackgroundremover-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/videobackgroundremover-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/videobackgroundremover-ai/llms/videobackgroundremover-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/videobackgroundremover-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/videobackgroundremover-ai/well-known/videobackgroundremover-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/videobackgroundremover-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/videobackgroundremover-ai/hosts/videobackgroundremover-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/videobackgroundremover-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/videobackgroundremover-ai/vendors/videobackgroundremover-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/videobackgroundremover-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/videobackgroundremover-ai/authentication/videobackgroundremover-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/videobackgroundremover-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/videobackgroundremover-ai/security/videobackgroundremover-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videobackgroundremover-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videobackgroundremover.ai
- group: docs
  title: ''
  type: Documentation
  url: https://videobackgroundremover.ai/video-background-remover-api
- group: commercial
  title: ''
  type: Pricing
  url: https://videobackgroundremover.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://videobackgroundremover.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://videobackgroundremover.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://videobackgroundremover.ai/contact
created: '2026-11-13'
description: Video Background Remover builds focused web tools that let users edit video by removing backgrounds. Their service offers a free preview of the first five seconds of any video, keeping sound, and charges credits only for the downloaded output. The platform provides an API and MCP for developers to integrate background removal into AI assistants and scripts, supporting various output formats. Contact is via hello@videobackgroundremover.ai, and the team emphasizes transparent pricing and privacy policies.
image: https://videobackgroundremover.ai/og.png
json_schemas:
- name: CreateRequest
  property_count: 12
  slug: videobackgroundremover-ai-create-request
- name: Estimate
  property_count: 11
  slug: videobackgroundremover-ai-estimate
- name: ExportRequest
  property_count: 3
  slug: videobackgroundremover-ai-export-request
- name: JobFile
  property_count: 6
  slug: videobackgroundremover-ai-job-file
- name: JobView
  property_count: 17
  slug: videobackgroundremover-ai-job-view
- name: SingleUpload
  property_count: 3
  slug: videobackgroundremover-ai-single-upload
jsonld:
- class_count: 14
  name: Videobackgroundremover Ai Context
  property_count: 43
  slug: videobackgroundremover-ai-context
layout: provider
modified: '2026-11-13'
name: Video Background Remover
nav: Providers
network: true
overview: 'Video Background Remover publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Jobs API. Tagged areas include Video, Background, Removal, Artificial Intelligence, and Media.


  The Video Background Remover catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Video Background Remover''s developer surface includes authentication, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Video Background Remover Plans Pricing
  plan_count: 4
  slug: videobackgroundremover-ai-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Video Background Remover API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 3
  slug: videobackgroundremover-ai-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.09
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 68.8
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Video Background Remover Authentication
  slug: videobackgroundremover-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Video Background Remover Domain Security
  slug: videobackgroundremover-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: videobackgroundremover-ai
tags:
- Video
- Background
- Removal
- Artificial Intelligence
- Media
- Editing
website: https://videobackgroundremover.ai
---
