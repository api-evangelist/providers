---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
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
    cli: false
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
    mcp_server: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Shuffle Agentic Access
  operation_count: 17
  slug: addshuffle-com-agentic-access
  summary_line: 17 operations · 12 acting
api_count: 1
apis:
- baseURL: https://www.textshuffle.com
  baseurl_source: declared
  description: The Credits API from Shuffle — 4 operation(s) for credits.
  name: Shuffle Credits API
  slug: addshuffle-com-credits-api
- baseURL: https://www.textshuffle.com
  baseurl_source: declared
  description: The L402 API from Shuffle — 3 operation(s) for l402.
  name: Shuffle L402 API
  slug: addshuffle-com-l402-api
- baseURL: https://www.textshuffle.com
  baseurl_source: declared
  description: The Manual Mode API from Shuffle — 5 operation(s) for manual mode.
  name: Shuffle Manual Mode API
  slug: addshuffle-com-manual-mode-api
- baseURL: https://www.textshuffle.com
  baseurl_source: declared
  description: The Utilities API from Shuffle — 1 operation(s) for utilities.
  name: Shuffle Utilities API
  slug: addshuffle-com-utilities-api
- baseURL: https://www.textshuffle.com
  baseurl_source: declared
  description: The Video Chain API from Shuffle — 4 operation(s) for video chain.
  name: Shuffle Video Chain API
  slug: addshuffle-com-video-chain-api
- description: Hosted remote MCP server (Streamable HTTP, OAuth) that lets Claude, ChatGPT, Cursor, Codex and other agents run a business's Instagram, Facebook, TikTok, YouTube and Google Business accounts through S
  name: Shuffle MCP Server
  slug: addshuffle-com-mcp
artifact_total: 23
common:
- group: build
  href: https://artifacts.apis.io/addshuffle-com/mcp/addshuffle-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/addshuffle-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/addshuffle-com/well-known/addshuffle-com-clawhub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/addshuffle-com-clawhub-security.txt
- group: start
  title: ''
  type: Login
  url: https://www.textshuffle.com/login
- group: other
  href: https://artifacts.apis.io/addshuffle-com/capabilities/addshuffle-com-capability-edges.yml
  title: Shuffle Business Capability Map
  type: CapabilityMap
  url: capabilities/addshuffle-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/addshuffle-com/agentic-access/addshuffle-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/addshuffle-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/addshuffle-com/plans/addshuffle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/addshuffle-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/addshuffle-com/rules/addshuffle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/addshuffle-com-rules.yml
- group: design
  href: https://artifacts.apis.io/addshuffle-com/json-ld/addshuffle-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/addshuffle-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/addshuffle-com/vocabulary/addshuffle-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/addshuffle-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/addshuffle-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/addshuffle-com/data-model/addshuffle-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/addshuffle-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/addshuffle-com/errors/addshuffle-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/addshuffle-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/addshuffle-com/conformance/addshuffle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/addshuffle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/addshuffle-com/llms/addshuffle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/addshuffle-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/addshuffle-com/well-known/addshuffle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/addshuffle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/addshuffle-com/hosts/addshuffle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/addshuffle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/addshuffle-com/vendors/addshuffle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/addshuffle-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.textshuffle.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.textshuffle.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.textshuffle.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.textshuffle.com/plans
- group: auth
  href: https://artifacts.apis.io/addshuffle-com/security/addshuffle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/addshuffle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.textshuffle.com/
- group: commercial
  href: https://artifacts.apis.io/addshuffle-com/terms/addshuffle-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/addshuffle-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/addshuffle-com/privacy/addshuffle-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/addshuffle-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/addshuffle-com/eligibility/addshuffle-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/addshuffle-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/addshuffle-com/ai-preferences/addshuffle-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/addshuffle-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/addshuffle-com/data-license/addshuffle-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/addshuffle-com-data-license.yml
created: '2026-10-31'
description: Shuffle is an AI‑powered social media manager that creates, schedules, and publishes posts across multiple platforms, answers customer inquiries, and lets users approve content via text or a web interface. Positioned as a social media manager for AI agents, it helps brands automate their online presence while retaining human oversight, enabling efficient, AI‑driven engagement with audiences. Shuffle publishes a hosted OAuth-protected MCP server at app.addshuffle.com (registered as com.addshuffle/shuffle) so agents such as Claude, ChatGPT, Cursor and Codex can post, schedule and answer on connected accounts.
image: https://www.textshuffle.com/showcase/selected-1.webp
json_schemas:
- name: ChainSettings
  property_count: 6
  slug: addshuffle-com-chain-settings
- name: CreditBalance
  property_count: 4
  slug: addshuffle-com-credit-balance
- name: CreditTransaction
  property_count: 6
  slug: addshuffle-com-credit-transaction
- name: L402Offer
  property_count: 8
  slug: addshuffle-com-l402-offer
- name: Progress
  property_count: 5
  slug: addshuffle-com-progress
jsonld:
- class_count: 6
  name: Addshuffle Com Context
  property_count: 25
  slug: addshuffle-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.addshuffle.com requiring OAuth; 20 tools listed.
  name: Shuffle MCP Server
  slug: shuffle-mcp-server
modified: '2026-12-17'
name: Shuffle
nav: Providers
network: true
overview: 'Shuffle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Credits API, L402 API, Manual Mode API, and 3 more. Tagged areas include Artificial Intelligence, Social Media, Automation, Marketing, and Software-as-a-Service.


  The Shuffle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shuffle''s developer surface includes support, pricing, and 26 more developer resources.'
plans:
- name: Shuffle Plans Pricing
  plan_count: 4
  slug: addshuffle-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Shuffle Rate Limits
  slug: addshuffle-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Shuffle API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: addshuffle-com-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.15
  coverage:
    artifact_dirs: 37
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 27.2
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/addshuffle-com/addshuffle-com-2026-12-08T091107.png
security:
- kind: authentication
  name: Shuffle Authentication
  slug: addshuffle-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Shuffle Domain Security
  slug: addshuffle-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: cancel-video-chain
  slug: cancel-video-chain
  url: https://artifacts.apis.io/addshuffle-com/skills/cancel-video-chain.md
- name: create-video-chain
  slug: create-video-chain
  url: https://artifacts.apis.io/addshuffle-com/skills/create-video-chain.md
- name: get-video-chain-status
  slug: get-video-chain-status
  url: https://artifacts.apis.io/addshuffle-com/skills/get-video-chain-status.md
- name: retry-step
  slug: retry-step
  url: https://artifacts.apis.io/addshuffle-com/skills/retry-step.md
slug: addshuffle-com
tags:
- Artificial Intelligence
- Social Media
- Automation
- Marketing
- Software-as-a-Service
website: https://www.textshuffle.com/
---
