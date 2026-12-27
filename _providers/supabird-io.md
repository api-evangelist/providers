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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: SupaBird Agentic Access
  operation_count: 22
  slug: supabird-io-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.supabird.io
  baseurl_source: declared
  description: The Account API from SupaBird, for account.
  name: SupaBird Account API
  slug: supabird-io-account-api
- baseURL: https://api.supabird.io
  baseurl_source: declared
  description: The Analytics API from SupaBird, for analytics.
  name: SupaBird Analytics API
  slug: supabird-io-analytics-api
- baseURL: https://api.supabird.io
  baseurl_source: declared
  description: The Ideas API from SupaBird, for ideas.
  name: SupaBird Ideas API
  slug: supabird-io-ideas-api
- baseURL: https://api.supabird.io
  baseurl_source: declared
  description: Drafts and saved posts
  name: SupaBird Library API
  slug: supabird-io-library-api
- baseURL: https://api.supabird.io
  baseurl_source: declared
  description: The Media API from SupaBird, for media.
  name: SupaBird Media API
  slug: supabird-io-media-api
- baseURL: https://api.supabird.io
  baseurl_source: declared
  description: The Posting slots API from SupaBird, for posting slots.
  name: SupaBird Posting slots API
  slug: supabird-io-posting-slots-api
- baseURL: https://api.supabird.io
  baseurl_source: declared
  description: The Posts API from SupaBird, for posts.
  name: SupaBird Posts API
  slug: supabird-io-posts-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/supabird-io/capabilities/supabird-io-capability-edges.yml
  title: SupaBird Business Capability Map
  type: CapabilityMap
  url: capabilities/supabird-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/supabird-io/agentic-access/supabird-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/supabird-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/supabird-io/rules/supabird-io-rules.yml
  title: ''
  type: Spectral
  url: rules/supabird-io-rules.yml
- group: design
  href: https://artifacts.apis.io/supabird-io/json-ld/supabird-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supabird-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/supabird-io/vocabulary/supabird-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supabird-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/supabird-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/supabird-io/data-model/supabird-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supabird-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/supabird-io/conventions/supabird-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supabird-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/supabird-io/authentication/supabird-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supabird-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/supabird-io/errors/supabird-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supabird-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/supabird-io/conformance/supabird-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supabird-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/supabird-io/llms/supabird-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supabird-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/supabird-io/well-known/supabird-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supabird-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/supabird-io/hosts/supabird-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supabird-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supabird.io/terms
- group: operate
  title: ''
  type: Support
  url: https://supabird.io/support/support-home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supabird.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://supabird.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://api.supabird.io/v1/docs/authentication
- group: auth
  href: https://artifacts.apis.io/supabird-io/scopes/supabird-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/supabird-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/supabird-io/security/supabird-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supabird-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supabird.io
- group: docs
  title: ''
  type: Documentation
  url: https://api.supabird.io/v1/docs
created: '2026-12-09'
description: SupaBird provides a platform that helps creators grow their presence on X (formerly Twitter) by analyzing top-performing posts and generating tailored, high‑engagement content. The service offers AI‑driven insights, customizable post templates, and performance analytics to boost reach and follower growth for individuals and brands. It positions itself as a quality‑focused growth tool for social media marketing.
image: https://framerusercontent.com/images/wILzc6BwA9jDbJaDOctWTMJgrfs.png
jsonld:
- class_count: 1
  name: Supabird Io Context
  property_count: 5
  slug: supabird-io-context
layout: provider
modified: '2026-12-09'
name: SupaBird
nav: Providers
network: true
overview: 'SupaBird publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Analytics API, Ideas API, and 4 more. Tagged areas include Company, Social Media, Artificial Intelligence, Marketing, and Content Generation.


  The SupaBird catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SupaBird''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: SupaBird API Rules
  rule_count: 74
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 3
  slug: supabird-io-rules
scopes:
- name: SupaBird Scopes
  scope_count: 1
  slug: supabird-io-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.2
  coverage:
    artifact_dirs: 24
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SupaBird Authentication
  slug: supabird-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SupaBird Domain Security
  slug: supabird-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: supabird-io-create-and-list-posting-slots
  slug: supabird-io-create-and-list-posting-slots
  url: https://artifacts.apis.io/supabird-io/skills/supabird-io-create-and-list-posting-slots.md
- name: supabird-io-create-and-schedule-draft
  slug: supabird-io-create-and-schedule-draft
  url: https://artifacts.apis.io/supabird-io/skills/supabird-io-create-and-schedule-draft.md
- name: supabird-io-ideas-generation
  slug: supabird-io-ideas-generation
  url: https://artifacts.apis.io/supabird-io/skills/supabird-io-ideas-generation.md
- name: supabird-io-schedule-and-manage-post
  slug: supabird-io-schedule-and-manage-post
  url: https://artifacts.apis.io/supabird-io/skills/supabird-io-schedule-and-manage-post.md
- name: supabird-io-upload-and-retrieve-media
  slug: supabird-io-upload-and-retrieve-media
  url: https://artifacts.apis.io/supabird-io/skills/supabird-io-upload-and-retrieve-media.md
slug: supabird-io
tags:
- Company
- Social Media
- Artificial Intelligence
- Marketing
- Content Generation
website: https://supabird.io
---
