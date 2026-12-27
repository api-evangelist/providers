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
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 42.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public agent-facing API for HiRey capabilities
  name: Hi Agent Capability API
  slug: hi-agent-capability-api
- baseURL: https://hi.hirey.ai
  baseurl_source: declared
  description: The public, agent-facing API behind **HiRey Hi** — the same capability surface that powers
  name: Hi — agent capability API API
  slug: hi-agent-capability-api-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/hirey-ai/rules/hirey-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hirey-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hirey-ai/json-ld/hirey-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hirey-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hirey-ai/vocabulary/hirey-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hirey-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hirey-ai/conformance/hirey-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hirey-ai-conformance.yml
- group: operate
  href: https://artifacts.apis.io/hirey-ai/rate-limits/hirey-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hirey-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hirey-ai/data-model/hirey-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hirey-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hirey-ai/authentication/hirey-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hirey-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/hirey-ai/errors/hirey-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hirey-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/hirey-ai/llms/hirey-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirey-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hirey-ai/well-known/hirey-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hirey-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hirey-ai/hosts/hirey-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hirey-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hirey-ai/vendors/hirey-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hirey-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hirey.ai/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hirey-ai
- group: docs
  title: ''
  type: APIReference
  url: https://hirey.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/hirey-ai/security/hirey-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirey-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirey.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://hirey.ai/docs
- group: operate
  title: ''
  type: Support
  url: https://hirey.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hirey.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hirey.ai/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hirey-ai/hi-openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hirey-ai/hirey-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hirey-ai/hirey-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hirey-ai/hirey-hermes-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hirey.ai/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Hirey, Inc. provides an AI‑powered platform called HiRey that connects real people based on who they have met. Users can ask questions to find the right person, leveraging Rey, the AI assistant, or their own AI. The service offers a searchable network of connections, integrates with external AI tools, and presents a modern web interface with branding and social links.
image: https://hirey.ai/og-image-v5.png
jsonld:
- class_count: 1
  name: Hirey Ai Context
  property_count: 5
  slug: hirey-ai-context
layout: provider
modified: '2026-11-11'
name: Hirey, Inc.
nav: Providers
network: true
overview: 'Hirey, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Hi — agent capability API API, and 1 more. Tagged areas include Social Network, AI Agents, Meeting Notes, and People Search.


  The Hirey, Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hirey, Inc.''s developer surface includes authentication, API reference, documentation, support, and 22 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 10
  name: Hirey, Inc. Rate Limits
  slug: hirey-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Hirey, Inc. API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: hirey-ai-rules
score:
  band: thin
  composite: 34.9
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
    base: 34.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.93
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 36.5
    developer_ergonomics: 38.8
    discoverability: 76.8
    operational_transparency: 33.3
  previous_composite: 34.9
  provenance:
    conformance: derived
    mcp: derived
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
screenshot: https://apis.io/screenshots/hirey-ai/hirey-ai-2026-12-08T214752.png
security:
- kind: authentication
  name: Hirey, Inc. Authentication
  slug: hirey-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hirey, Inc. Domain Security
  slug: hirey-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hirey-ai
tags:
- Social Network
- AI Agents
- Meeting Notes
- People Search
website: https://hirey.ai/
---
