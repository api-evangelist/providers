---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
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
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: AISongAgent.com Agentic Access
  operation_count: 13
  slug: aisongagent-com-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server that gives AI assistants the studio songwriting sessions, signed in with OAuth 2.1 and PKCE and spending the user credits at studio prices.
  name: AISongAgent.com MCP Server
  slug: aisongagent-com-mcp-server
- baseURL: https://aisongagent.com
  baseurl_source: declared
  description: Songwriting agent tools, matching the MCP server tools.
  name: AISongAgent.com Tools API
  slug: aisongagent-com-tools-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/aisongagent-com/agentic-access/aisongagent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aisongagent-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aisongagent-com/rate-limits/aisongagent-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aisongagent-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aisongagent-com/plans/aisongagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aisongagent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aisongagent-com/rules/aisongagent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aisongagent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aisongagent-com/vocabulary/aisongagent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aisongagent-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aisongagent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aisongagent-com/conventions/aisongagent-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aisongagent-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/aisongagent-com/conventions/aisongagent-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aisongagent-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aisongagent-com/authentication/aisongagent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aisongagent-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aisongagent-com/scopes/aisongagent-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aisongagent-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/aisongagent-com/conformance/aisongagent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aisongagent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aisongagent-com/llms/aisongagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aisongagent-com-llms.txt
- group: build
  href: https://artifacts.apis.io/aisongagent-com/mcp/aisongagent-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aisongagent-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aisongagent-com/well-known/aisongagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aisongagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aisongagent-com/hosts/aisongagent-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aisongagent-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/aisongagent-com/integrations/aisongagent-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aisongagent-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aisongagent-com/vendors/aisongagent-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aisongagent-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aisongagent-com/security/aisongagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aisongagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aisongagent.com
- group: docs
  title: ''
  type: Documentation
  url: https://aisongagent.com/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://aisongagent.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://aisongagent.com/create
- group: commercial
  title: ''
  type: Pricing
  url: https://aisongagent.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://aisongagent.com/support
- group: start
  title: ''
  type: SignUp
  url: https://aisongagent.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aisongagent.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aisongagent.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aisongagent.com/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aisongagent.com/acceptable-use
created: '2026-12-24'
description: 'AISongAgent.com is an AI songwriter you chat with: it drafts lyrics and rap verses, revises them on request like a co-writer, keeps every version and the lines you pin, checks meter and rhyme, and can sing the result as a demo or studio render. It exposes the same songwriting sessions to AI agents through a remote OAuth-protected MCP server and to code through a REST tool API keyed by account API keys, billed in credits.'
image: https://aisongagent.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aisongagent.com over streamable HTTP requiring OAuth; 12 tools listed.
  name: AISongAgent.com MCP Server
  slug: com-aisongagent-mcp
modified: '2026-12-24'
name: AISongAgent.com
nav: Providers
network: true
overview: 'AISongAgent.com publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Tools API, and 1 more. Tagged areas include Company, Artificial Intelligence, Music, Songwriting, and Lyrics.


  The AISongAgent.com catalog on APIs.io includes 1 Spectral governance ruleset.


  AISongAgent.com''s developer surface includes authentication, documentation, engineering blog, getting-started guide, pricing, support, signup flow, and 22 more developer resources.'
plans:
- name: AISongAgent.com Plans Pricing
  plan_count: 10
  slug: aisongagent-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: AISongAgent.com Rate Limits
  slug: aisongagent-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: AISongAgent.com API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: aisongagent-com-rules
scopes:
- name: AISongAgent.com Scopes
  scope_count: 4
  slug: aisongagent-com-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AISongAgent.com Authentication
  slug: aisongagent-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AISongAgent.com Domain Security
  slug: aisongagent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: co-write-lyrics
  slug: aisongagent-com-co-write-lyrics
  url: https://artifacts.apis.io/aisongagent-com/skills/aisongagent-com-co-write-lyrics.md
- name: render-song
  slug: aisongagent-com-render-song
  url: https://artifacts.apis.io/aisongagent-com/skills/aisongagent-com-render-song.md
slug: aisongagent-com
tags:
- Company
- Artificial Intelligence
- Music
- Songwriting
- Lyrics
- MCP
- Generative AI
website: https://aisongagent.com
---
