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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Zapmatte Agentic Access
  operation_count: 5
  slug: zapmatte-com-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://zapmatte.com
  baseurl_source: declared
  description: Credit balance
  name: Zapmatte Account API
  slug: zapmatte-com-account-api
- baseURL: https://zapmatte.com
  baseurl_source: declared
  description: Start a removal and follow it
  name: Zapmatte Jobs API
  slug: zapmatte-com-jobs-api
- baseURL: https://zapmatte.com
  baseurl_source: declared
  description: Screen a clip and get a one-time upload URL
  name: Zapmatte Upload API
  slug: zapmatte-com-upload-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/zapmatte-com/capabilities/zapmatte-com-capability-edges.yml
  title: Zapmatte Business Capability Map
  type: CapabilityMap
  url: capabilities/zapmatte-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/zapmatte-com/data-model/zapmatte-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zapmatte-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/zapmatte-com/agentic-access/zapmatte-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zapmatte-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zapmatte-com/plans/zapmatte-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zapmatte-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zapmatte-com/rules/zapmatte-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zapmatte-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zapmatte-com/vocabulary/zapmatte-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zapmatte-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/zapmatte-com/security/zapmatte-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zapmatte-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/zapmatte-com/errors/zapmatte-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zapmatte-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zapmatte-com/conformance/zapmatte-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zapmatte-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zapmatte-com/llms/zapmatte-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zapmatte-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zapmatte-com/mcp/zapmatte-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zapmatte-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zapmatte-com/well-known/zapmatte-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zapmatte-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zapmatte-com/well-known/zapmatte-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zapmatte-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zapmatte-com/hosts/zapmatte-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zapmatte-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zapmatte-com/vendors/zapmatte-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zapmatte-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zapmatte.com/terms
- group: operate
  title: ''
  type: Support
  url: https://zapmatte.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zapmatte.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://zapmatte.com/pricing
- group: auth
  href: https://artifacts.apis.io/zapmatte-com/security/zapmatte-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zapmatte-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zapmatte-com/security/zapmatte-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zapmatte-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zapmatte.com
- group: docs
  title: ''
  type: Documentation
  url: https://zapmatte.com/developers
created: '2026-11-22'
description: Zapmatte provides an online service that removes green, blue, or teal screens from video clips, delivering transparent backgrounds suitable for editing. Users upload footage and are charged per second of processed video, with failed jobs refunded. The platform supports multiple output formats including ProRes 4444 with alpha, transparent WebM, and MP4 with solid colour backgrounds, catering to creators and post‑production workflows.
image: https://zapmatte.com/opengraph-image.png?opengraph-image.3vd76eujqvxwc.png
json_schemas:
- name: Credits
  property_count: 0
  slug: zapmatte-com-credits
- name: RemovalRequest
  property_count: 0
  slug: zapmatte-com-removal-request
- name: RemovalStarted
  property_count: 0
  slug: zapmatte-com-removal-started
- name: RemovalStatus
  property_count: 0
  slug: zapmatte-com-removal-status
- name: UploadRequest
  property_count: 0
  slug: zapmatte-com-upload-request
- name: UploadResponse
  property_count: 0
  slug: zapmatte-com-upload-response
layout: provider
mcp_servers:
- description: Remote MCP server at zapmatte.com requiring an API key.
  name: Zapmatte MCP Server
  slug: zapmatte-com-mcp-yml
modified: '2026-11-22'
name: Zapmatte
nav: Providers
network: true
overview: 'Zapmatte publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Jobs API, and Upload API. Tagged areas include Company, Video, Green Screen, Chroma Key, and Background Removal.


  The Zapmatte catalog on APIs.io includes 1 Spectral governance ruleset.


  Zapmatte''s developer surface includes support, pricing, documentation, and 20 more developer resources.'
plans:
- name: Zapmatte Plans Pricing
  plan_count: 4
  slug: zapmatte-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Zapmatte API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 5
    warn: 1
  slug: zapmatte-com-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 59.6
    developer_ergonomics: 14.0
    discoverability: 91.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Zapmatte Domain Security
  slug: zapmatte-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zapmatte Vulnerability Disclosure
  slug: zapmatte-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zapmatte-com
tags:
- Company
- Video
- Green Screen
- Chroma Key
- Background Removal
- Media Processing
website: https://zapmatte.com
---
