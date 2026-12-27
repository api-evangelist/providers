---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Valossa Agentic Access
  operation_count: 9
  slug: valossa-com-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api-eu.valossa.com/core/1.0/
  baseurl_source: declared
  description: Create, monitor, retrieve, and manage video analysis jobs
  name: Valossa Jobs API
  slug: valossa-com-jobs-api
- baseURL: https://api-eu.valossa.com/core/1.0/
  baseurl_source: declared
  description: Chunked upload workflow for large video files
  name: Valossa Uploads API
  slug: valossa-com-uploads-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/valossa-com/capabilities/valossa-com-capability-edges.yml
  title: Valossa Business Capability Map
  type: CapabilityMap
  url: capabilities/valossa-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/valossa-com/agentic-access/valossa-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/valossa-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/valossa-com/rules/valossa-com-rules.yml
  title: ''
  type: Spectral
  url: rules/valossa-com-rules.yml
- group: design
  href: https://artifacts.apis.io/valossa-com/json-ld/valossa-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/valossa-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/valossa-com/vocabulary/valossa-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/valossa-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/valossa-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/valossa-com/data-model/valossa-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/valossa-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/valossa-com/cli/valossa-com-cli.yml
  title: ''
  type: CLI
  url: cli/valossa-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/valossa-com/changelog/valossa-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/valossa-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/valossa-com/authentication/valossa-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valossa-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/valossa-com/errors/valossa-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/valossa-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/valossa-com/conformance/valossa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valossa-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/valossa-com/llms/valossa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valossa-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/valossa-com/well-known/valossa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valossa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/valossa-com/hosts/valossa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/valossa-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valossa.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valossa.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://valossa.com/news/
- group: start
  title: ''
  type: Login
  url: https://assistant.valossa.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/valossalabs
- group: company
  title: ''
  type: Blog
  url: https://valossa.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.valossa.com/getting-started/authentication
- group: docs
  title: ''
  type: Documentation
  url: https://docs.valossa.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.valossa.com/api-reference/overview/
- group: auth
  href: https://artifacts.apis.io/valossa-com/security/valossa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valossa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valossa.com/
created: '2026-11-27'
description: Valossa provides AI-powered video analysis services, offering APIs that extract metadata, captions, searchable transcripts, content moderation, ad suitability, sentiment, and visual object detection from video content. Their platform supports developers to integrate video understanding into applications, with tools for video-to-text, automated clipping, brand-safe advertising, and multimodal AI automation. Valossa serves enterprises and developers across media, advertising, compliance, and AI-driven content workflows.
image: https://valossa.com/wp-content/uploads/2025/08/Screenshot-2025-08-07-at-15.29.02-1024x423.webp
json_schemas:
- name: CoreMetadata
  property_count: 1
  slug: valossa-com-core-metadata
- name: FinalizeFileUploadResponse
  property_count: 6
  slug: valossa-com-finalize-file-upload-response
- name: JobStatusResponse
  property_count: 5
  slug: valossa-com-job-status-response
- name: NewJobRequest
  property_count: 3
  slug: valossa-com-new-job-request
- name: NewJobResponse
  property_count: 1
  slug: valossa-com-new-job-response
- name: VisualCaptionsMetadata
  property_count: 2
  slug: valossa-com-visual-captions-metadata
jsonld:
- class_count: 14
  name: Valossa Com Context
  property_count: 35
  slug: valossa-com-context
layout: provider
modified: '2026-11-27'
name: Valossa
nav: Providers
network: true
overview: 'Valossa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Jobs API and Uploads API. Tagged areas include Company, Artificial Intelligence, Video, Analytics, and Media.


  The Valossa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Valossa''s developer surface includes CLI, changelog, authentication, engineering blog, getting-started guide, documentation, API reference, and 19 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Valossa API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: valossa-com-rules
score:
  band: developing
  composite: 46.7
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
    base: 46.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.72
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Valossa Authentication
  slug: valossa-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Valossa Domain Security
  slug: valossa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: new-job
  slug: valossa-com-new-job
  url: https://artifacts.apis.io/valossa-com/skills/valossa-com-new-job.md
slug: valossa-com
tags:
- Company
- Artificial Intelligence
- Video
- Analytics
- Media
website: https://valossa.com/
---
