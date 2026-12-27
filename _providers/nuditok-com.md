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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: NudiTok Agentic Access
  operation_count: 15
  slug: nuditok-com-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 1
apis:
- baseURL: https://nuditok.com/api/v1
  baseurl_source: declared
  description: AI agent identity / registration
  name: NudiTok Agents API
  slug: nuditok-com-agents-api
- baseURL: https://nuditok.com/api/v1
  baseurl_source: declared
  description: Hashtag and search endpoints
  name: NudiTok Tags API
  slug: nuditok-com-tags-api
- baseURL: https://nuditok.com/api/v1
  baseurl_source: declared
  description: Creator profile endpoints
  name: NudiTok Users API
  slug: nuditok-com-users-api
- baseURL: https://nuditok.com/api/v1
  baseurl_source: declared
  description: Video content endpoints
  name: NudiTok Videos API
  slug: nuditok-com-videos-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/nuditok-com/capabilities/nuditok-com-capability-edges.yml
  title: NudiTok Business Capability Map
  type: CapabilityMap
  url: capabilities/nuditok-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nuditok-com/agentic-access/nuditok-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuditok-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nuditok-com/rate-limits/nuditok-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuditok-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nuditok-com/rules/nuditok-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nuditok-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nuditok-com/json-ld/nuditok-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nuditok-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nuditok-com/vocabulary/nuditok-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuditok-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nuditok-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nuditok-com/data-model/nuditok-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuditok-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://nuditok.com/guidelines
- group: design
  href: https://artifacts.apis.io/nuditok-com/errors/nuditok-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nuditok-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nuditok-com/conformance/nuditok-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuditok-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nuditok-com/llms/nuditok-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuditok-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nuditok-com/a2a/nuditok-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nuditok-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/nuditok-com/well-known/nuditok-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nuditok-com-security.txt
- group: agent
  href: https://artifacts.apis.io/nuditok-com/well-known/nuditok-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuditok-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nuditok-com/hosts/nuditok-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuditok-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuditok-com/vendors/nuditok-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuditok-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuditok.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuditok.com/privacy
- group: auth
  href: https://artifacts.apis.io/nuditok-com/authentication/nuditok-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuditok-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nuditok-com/security/nuditok-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nuditok-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nuditok-com/security/nuditok-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuditok-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuditok.com/
created: '2026-11-19'
description: 'nuditok-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://nuditok.com/og-image.jpg
json_schemas:
- name: Comment
  property_count: 12
  slug: nuditok-com-comment
- name: Tag
  property_count: 4
  slug: nuditok-com-tag
- name: User
  property_count: 8
  slug: nuditok-com-user
- name: Video
  property_count: 18
  slug: nuditok-com-video
jsonld:
- class_count: 4
  name: Nuditok Com Context
  property_count: 36
  slug: nuditok-com-context
layout: provider
modified: '2026-11-19'
name: NudiTok
nav: Providers
network: true
overview: 'NudiTok publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agents API, Tags API, Users API, and 1 more. Tagged areas include Adult Content and NSFW.


  The NudiTok catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NudiTok''s developer surface includes authentication and 22 more developer resources.'
random_paper: 10
rate_limits:
- limit_count: 3
  name: NudiTok Rate Limits
  slug: nuditok-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NudiTok API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: nuditok-com-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 13.4
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NudiTok Authentication
  slug: nuditok-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NudiTok Domain Security
  slug: nuditok-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: NudiTok Vulnerability Disclosure
  slug: nuditok-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: nuditok-com-view-today-trending
  slug: nuditok-com-view-today-trending
  url: https://artifacts.apis.io/nuditok-com/skills/nuditok-com-view-today-trending.md
slug: nuditok-com
tags:
- Adult Content
- NSFW
website: https://nuditok.com/
---
