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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Gessa provides a developer platform for AI‑generated games and related services.
  name: Gessa AI
  slug: gessa-ai
- baseURL: https://api.gessa.ai
  baseurl_source: declared
  description: 'Gessa API as documented publicly: 162 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Gessa API
  slug: gessa-ai-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/gessa-ai/rules/gessa-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gessa-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gessa-ai/vocabulary/gessa-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gessa-ai-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/gessa-ai/authentication/gessa-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gessa-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/gessa-ai/conformance/gessa-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gessa-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gessa-ai/llms/gessa-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gessa-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/gessa-ai/well-known/gessa-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gessa-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gessa-ai/hosts/gessa-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gessa-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gessa-ai/vendors/gessa-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gessa-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/gessa-ai/packages/gessa-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/gessa-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/gessa-ai/packages/gessa-ai-packages.yml
  title: ''
  type: Packages
  url: packages/gessa-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gessa.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gessa.ai/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://gessa.ai/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gessa.ai/developers/
- group: company
  title: ''
  type: Blog
  url: https://gessa.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://gessa.ai/docs/creator/mcp/quickstart/
- group: auth
  href: https://artifacts.apis.io/gessa-ai/security/gessa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gessa-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gessa.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gessa.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gessa.ai/.well-known/skills/index.json
created: '2026-11-09'
description: Gessa is an AI‑powered browser game platform that lets creators build, share, and play multiplayer games directly in the web. It offers free AI‑generated models, textures, audio, and a built‑in game engine with WebGPU/WebGL support. Players can discover games, join friends, and collaborate on projects, while developers access API keys with scoped permissions for integration. The service combines a community hub, AI tools, and real‑time networking to enable rapid game creation and distribution.
image: https://gessa.ai/og.png
layout: provider
modified: '2026-11-09'
name: Gessa
nav: Providers
network: true
overview: 'Gessa is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Artificial Intelligence, Browser, Multiplayer, and Platform.


  The Gessa catalog on APIs.io includes 1 Spectral governance ruleset.


  Gessa''s developer surface includes authentication, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Gessa API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: gessa-ai-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 27.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gessa-ai/gessa-ai-2026-12-08T211908.png
security:
- kind: authentication
  name: Gessa Authentication
  slug: gessa-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gessa Domain Security
  slug: gessa-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gessa-ai
tags:
- Gaming
- Artificial Intelligence
- Browser
- Multiplayer
- Platform
website: https://gessa.ai/
---
