---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides video background removal capabilities via HTTP endpoints as described in the developer documentation.
  name: Video Background Remover API
  slug: video-background-remover-api
- baseURL: https://videobgremover.net
  baseurl_source: declared
  description: Video Background Remover API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Video Background Remover API
  slug: videobgremover-net-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/videobgremover-net/plans/videobgremover-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/videobgremover-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/videobgremover-net/rules/videobgremover-net-rules.yml
  title: ''
  type: Spectral
  url: rules/videobgremover-net-rules.yml
- group: design
  href: https://artifacts.apis.io/videobgremover-net/json-ld/videobgremover-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/videobgremover-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/videobgremover-net/vocabulary/videobgremover-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/videobgremover-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/videobgremover-net/data-model/videobgremover-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/videobgremover-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/videobgremover-net/security/videobgremover-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/videobgremover-net-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/videobgremover-net/conformance/videobgremover-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/videobgremover-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/videobgremover-net/mcp/videobgremover-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/videobgremover-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/videobgremover-net/well-known/videobgremover-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/videobgremover-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/videobgremover-net/hosts/videobgremover-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/videobgremover-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/videobgremover-net/vendors/videobgremover-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/videobgremover-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/videobgremover-net/security/videobgremover-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/videobgremover-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/videobgremover-net/security/videobgremover-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videobgremover-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videobgremover.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://videobgremover.net/developers
- group: docs
  title: ''
  type: Documentation
  url: https://videobgremover.net/api
- group: docs
  title: ''
  type: APIReference
  url: https://videobgremover.net/api
- group: start
  title: ''
  type: GettingStarted
  url: https://videobgremover.net/developers
- group: operate
  title: ''
  type: Support
  url: https://videobgremover.net/contact
- group: company
  title: ''
  type: Blog
  url: https://videobgremover.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://videobgremover.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://videobgremover.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://videobgremover.net/privacy
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is publicly available despite a developer portal.
  evidence:
  - status: 0
    url: https://api.videobgremover.net/openapi.json
  - status: 404
    url: https://videobgremover.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Video Background Remover provides an online API that removes video backgrounds to create transparent clips. Users can upload videos, have the service separate the subject from the background without needing a green screen, and download transparent WebM, MP4 or ProRes files. The platform offers free credits, pay‑as‑you‑go and subscription plans for creators, teams and studios, with pricing tiers based on processing minutes. It emphasizes privacy, does not use uploaded videos to train its models, and supports short‑lived signed URLs for secure uploads.
image: https://videobgremover.net/og/home.png
json_schemas:
- name: PostApiV1JobsRequest
  property_count: 2
  slug: videobgremover-net-post-api-v1-jobs-request
- name: PostApiV1UploadsImportRequest
  property_count: 1
  slug: videobgremover-net-post-api-v1-uploads-import-request
- name: PostJobsRequest
  property_count: 2
  slug: videobgremover-net-post-jobs-request
- name: PostUploadsIdCompleteRequest
  property_count: 1
  slug: videobgremover-net-post-uploads-id-complete-request
- name: PostUploadsImportRequest
  property_count: 2
  slug: videobgremover-net-post-uploads-import-request
- name: PostUploadsRequest
  property_count: 3
  slug: videobgremover-net-post-uploads-request
jsonld:
- class_count: 6
  name: Videobgremover Net Context
  property_count: 7
  slug: videobgremover-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at videobgremover.net.
  name: Video Background Remover MCP Server
  slug: videobgremover-net-mcp-yml
modified: '2026-11-28'
name: Video Background Remover
nav: Providers
network: true
overview: 'Video Background Remover is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video Editing, Background Removal, Transparent Video, and Media Processing.


  The Video Background Remover catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Video Background Remover''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Video Background Remover Plans Pricing
  plan_count: 6
  slug: videobgremover-net-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Video Background Remover API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: videobgremover-net-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 33.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 39.5
    discoverability: 51.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
  name: Video Background Remover Domain Security
  slug: videobgremover-net-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Video Background Remover Vulnerability Disclosure
  slug: videobgremover-net-vulnerability-disclosure
  summary_line: no policy recorded
slug: videobgremover-net
tags:
- Video Editing
- Background Removal
- Transparent Video
- Media Processing
website: https://videobgremover.net/
---
