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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: LinkDigest Agentic Access
  operation_count: 22
  slug: linkdigest-dev-agentic-access
  summary_line: 22 operations · 11 acting
api_count: 1
apis:
- baseURL: https://linkdigest.dev
  baseurl_source: declared
  description: The Capture API from LinkDigest — 2 operation(s) for capture.
  name: LinkDigest Capture API
  slug: linkdigest-dev-capture-api
- baseURL: https://linkdigest.dev
  baseurl_source: declared
  description: The Digest API from LinkDigest — 5 operation(s) for digest.
  name: LinkDigest Digest API
  slug: linkdigest-dev-digest-api
- baseURL: https://linkdigest.dev
  baseurl_source: declared
  description: The Health API from LinkDigest — 1 operation(s) for health.
  name: LinkDigest Health API
  slug: linkdigest-dev-health-api
- baseURL: https://linkdigest.dev
  baseurl_source: declared
  description: The Keys API from LinkDigest — 1 operation(s) for keys.
  name: LinkDigest Keys API
  slug: linkdigest-dev-keys-api
- baseURL: https://linkdigest.dev
  baseurl_source: declared
  description: The Radar API from LinkDigest — 3 operation(s) for radar.
  name: LinkDigest Radar API
  slug: linkdigest-dev-radar-api
- baseURL: https://linkdigest.dev
  baseurl_source: declared
  description: The Search API from LinkDigest — 1 operation(s) for search.
  name: LinkDigest Search API
  slug: linkdigest-dev-search-api
- baseURL: https://linkdigest.dev
  baseurl_source: declared
  description: The Usage API from LinkDigest — 1 operation(s) for usage.
  name: LinkDigest Usage API
  slug: linkdigest-dev-usage-api
- baseURL: https://linkdigest.dev
  baseurl_source: declared
  description: The Watch API from LinkDigest — 2 operation(s) for watch.
  name: LinkDigest Watch API
  slug: linkdigest-dev-watch-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/linkdigest-dev/capabilities/linkdigest-dev-capability-edges.yml
  title: LinkDigest Business Capability Map
  type: CapabilityMap
  url: capabilities/linkdigest-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/linkdigest-dev/agentic-access/linkdigest-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkdigest-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/linkdigest-dev/plans/linkdigest-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkdigest-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkdigest-dev/rules/linkdigest-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/linkdigest-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/linkdigest-dev/json-ld/linkdigest-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkdigest-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkdigest-dev/vocabulary/linkdigest-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkdigest-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linkdigest-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linkdigest-dev/data-model/linkdigest-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkdigest-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/linkdigest-dev/errors/linkdigest-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkdigest-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkdigest-dev/conformance/linkdigest-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkdigest-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkdigest-dev/llms/linkdigest-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkdigest-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkdigest-dev/mcp/linkdigest-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linkdigest-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linkdigest-dev/well-known/linkdigest-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkdigest-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkdigest-dev/hosts/linkdigest-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkdigest-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkdigest-dev/vendors/linkdigest-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkdigest-dev-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://linkdigest.dev/support
- group: start
  title: ''
  type: Login
  url: https://linkdigest.dev/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/jcaiagent7143-ui/linkdigest-mcp/releases/tag/v1.0.5
- group: docs
  title: ''
  type: APIReference
  url: https://linkdigest.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/linkdigest-dev/authentication/linkdigest-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkdigest-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linkdigest-dev/security/linkdigest-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkdigest-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkdigest.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://linkdigest.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://linkdigest.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://linkdigest.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkdigest.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkdigest.dev/terms
created: '2026-11-17'
description: LinkDigest provides a platform that extracts and transforms social media content from platforms like Xiaohongshu, Douyin, TikTok, YouTube, and X into AI‑ready structured data. Users can search by topic, retrieve posts, images, videos, transcripts, and comments, and receive the information in a verifiable JSON format. The service offers a closed‑loop workflow with both search tools and extraction tools, supporting up to 10 free credits for new users.
image: https://linkdigest.dev/opengraph-image?988e96b03bd6bf77
json_schemas:
- name: BatchListEntry
  property_count: 9
  slug: linkdigest-dev-batch-list-entry
- name: Batch
  property_count: 16
  slug: linkdigest-dev-batch
- name: CaptureResult
  property_count: 8
  slug: linkdigest-dev-capture-result
- name: Digest
  property_count: 45
  slug: linkdigest-dev-digest
- name: Radar
  property_count: 18
  slug: linkdigest-dev-radar
- name: Search
  property_count: 7
  slug: linkdigest-dev-search
jsonld:
- class_count: 14
  name: Linkdigest Dev Context
  property_count: 119
  slug: linkdigest-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at linkdigest.dev.
  name: LinkDigest MCP Server
  slug: linkdigest-dev-mcp-yml
modified: '2026-11-17'
name: LinkDigest
nav: Providers
network: true
overview: 'LinkDigest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Capture API, Digest API, Health API, and 5 more. Tagged areas include Artificial Intelligence, Social Media, Data Extraction, Search, and Content Aggregation.


  The LinkDigest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LinkDigest''s developer surface includes support, changelog, API reference, authentication, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: LinkDigest Plans Pricing
  plan_count: 3
  slug: linkdigest-dev-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: LinkDigest API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: linkdigest-dev-rules
score:
  band: developing
  composite: 48.2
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
    base: 48.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.22
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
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
screenshot: https://apis.io/screenshots/linkdigest-dev/linkdigest-dev-2026-12-08T224819.png
security:
- kind: authentication
  name: LinkDigest Authentication
  slug: linkdigest-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LinkDigest Domain Security
  slug: linkdigest-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: linkdigest-dev-create-watch
  slug: linkdigest-dev-create-watch
  url: https://artifacts.apis.io/linkdigest-dev/skills/linkdigest-dev-create-watch.md
slug: linkdigest-dev
tags:
- Artificial Intelligence
- Social Media
- Data Extraction
- Search
- Content Aggregation
website: https://linkdigest.dev/
---
