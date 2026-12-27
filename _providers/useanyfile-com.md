---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: AnyFile Agentic Access
  operation_count: 24
  slug: useanyfile-com-agentic-access
  summary_line: 24 operations · 11 acting
api_count: 1
apis:
- baseURL: https://www.useanyfile.com/api/v1
  baseurl_source: declared
  description: The Analytics API from AnyFile — 1 operation(s) for analytics.
  name: AnyFile Analytics API
  slug: useanyfile-com-analytics-api
- baseURL: https://www.useanyfile.com/api/v1
  baseurl_source: declared
  description: The AnyFile REST API API from AnyFile — 1 operation(s) for anyfile rest api.
  name: AnyFile AnyFile REST API
  slug: useanyfile-com-anyfile-rest-api-api
- baseURL: https://www.useanyfile.com/api/v1
  baseurl_source: declared
  description: The Files API from AnyFile — 4 operation(s) for files.
  name: AnyFile Files API
  slug: useanyfile-com-files-api
- baseURL: https://www.useanyfile.com/api/v1
  baseurl_source: declared
  description: The Folders API from AnyFile — 2 operation(s) for folders.
  name: AnyFile Folders API
  slug: useanyfile-com-folders-api
- baseURL: https://www.useanyfile.com/api/v1
  baseurl_source: declared
  description: The Requests API from AnyFile — 3 operation(s) for requests.
  name: AnyFile Requests API
  slug: useanyfile-com-requests-api
- baseURL: https://www.useanyfile.com/api/v1
  baseurl_source: declared
  description: The Shares API from AnyFile — 2 operation(s) for shares.
  name: AnyFile Shares API
  slug: useanyfile-com-shares-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/useanyfile-com/agentic-access/useanyfile-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/useanyfile-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/useanyfile-com/rules/useanyfile-com-rules.yml
  title: ''
  type: Spectral
  url: rules/useanyfile-com-rules.yml
- group: design
  href: https://artifacts.apis.io/useanyfile-com/json-ld/useanyfile-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/useanyfile-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/useanyfile-com/vocabulary/useanyfile-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/useanyfile-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/useanyfile-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/useanyfile-com/data-model/useanyfile-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/useanyfile-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/useanyfile-com/authentication/useanyfile-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/useanyfile-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/useanyfile-com/errors/useanyfile-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/useanyfile-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/useanyfile-com/conformance/useanyfile-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useanyfile-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useanyfile-com/llms/useanyfile-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useanyfile-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/useanyfile-com/well-known/useanyfile-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useanyfile-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/useanyfile-com/hosts/useanyfile-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useanyfile-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/useanyfile-com/vendors/useanyfile-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useanyfile-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.useanyfile.com/login
- group: auth
  href: https://artifacts.apis.io/useanyfile-com/security/useanyfile-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useanyfile-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useanyfile.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.useanyfile.com/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.useanyfile.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.useanyfile.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.useanyfile.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useanyfile.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.useanyfile.com/terms
created: '2026-11-27'
description: AnyFile provides a simple file sharing and request service, allowing users to upload files, generate share links, and collect file submissions without requiring recipient accounts. The platform offers tiered plans with varying storage, transfer limits, and active link counts, and includes analytics, branding, and security features. It also exposes a REST API and MCP for programmatic access, supporting authenticated operations via API keys or OAuth 2.0.
image: https://www.useanyfile.com/opengraph-image?553bcc854c025cd1
json_schemas:
- name: AggregateAnalytics
  property_count: 5
  slug: useanyfile-com-aggregate-analytics
- name: FileRequest
  property_count: 10
  slug: useanyfile-com-file-request
- name: File
  property_count: 8
  slug: useanyfile-com-file
- name: ShareAnalytics
  property_count: 5
  slug: useanyfile-com-share-analytics
- name: Share
  property_count: 7
  slug: useanyfile-com-share
- name: Submission
  property_count: 5
  slug: useanyfile-com-submission
jsonld:
- class_count: 13
  name: Useanyfile Com Context
  property_count: 30
  slug: useanyfile-com-context
layout: provider
modified: '2026-11-27'
name: AnyFile
nav: Providers
network: true
overview: 'AnyFile publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, AnyFile REST API, Files API, and 3 more. Tagged areas include File Sharing, Cloud Storage, MCP, and Software-as-a-Service.


  The AnyFile catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnyFile''s developer surface includes authentication, documentation, pricing, support, and 18 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AnyFile API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 7
  slug: useanyfile-com-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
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
    score: 0.0
security:
- kind: authentication
  name: AnyFile Authentication
  slug: useanyfile-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AnyFile Domain Security
  slug: useanyfile-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-api-index
  slug: useanyfile-com-getApiIndex
  url: https://artifacts.apis.io/useanyfile-com/skills/useanyfile-com-getApiIndex.md
slug: useanyfile-com
tags:
- File Sharing
- Cloud Storage
- MCP
- Software-as-a-Service
website: https://useanyfile.com/
---
