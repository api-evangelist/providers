---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Audora's music distribution platform, as described on the guides page. No machine‑readable contract was found.
  name: Audora API
  slug: audora-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/audora-music/plans/audora-music-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audora-music-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/audora-music/llms/audora-music-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audora-music-llms.txt
- group: agent
  href: https://artifacts.apis.io/audora-music/mcp/audora-music-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/audora-music-mcp.yml
- group: agent
  href: https://artifacts.apis.io/audora-music/well-known/audora-music-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audora-music-well-known.yml
- group: other
  href: https://artifacts.apis.io/audora-music/hosts/audora-music-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audora-music-hosts.yml
- group: other
  href: https://artifacts.apis.io/audora-music/vendors/audora-music-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audora-music-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://audora.music/artist/kj/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://audora.music/whats-new/
- group: auth
  href: https://artifacts.apis.io/audora-music/security/audora-music-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audora-music-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audora.music/
- group: docs
  title: ''
  type: Documentation
  url: https://audora.music/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://audora.music/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audora.music/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audora.music/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/audora-music/terms/audora-music-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audora-music-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audora-music/privacy/audora-music-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audora-music-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audora-music/eligibility/audora-music-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audora-music-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/audora-music/ai-preferences/audora-music-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/audora-music-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/audora-music/data-license/audora-music-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audora-music-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://audora.music/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract could be located despite documented API pages.
  evidence:
  - status: 200
    url: https://audora.music/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Audora provides distribution and promotion services for independent artists, run by A New World Record Scandinavia AB in Gothenburg, Sweden. Audora offers music upload, ISRC management, royalty tracking, and marketing tools, ensuring artists retain ownership of their ISRCs. The platform supports streaming, digital storefronts, and provides analytics for audience growth.
image: https://audora.music/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at audora.music.
  name: Audora MCP Server
  slug: audora-music-mcp-yml
modified: '2026-11-02'
name: Audora
nav: Providers
network: true
overview: 'Audora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Distribution, Promotion, Independent Artists, and Company.


  Audora''s developer surface includes changelog, documentation, pricing, and 17 more developer resources.'
plans:
- name: Audora Plans Pricing
  plan_count: 5
  slug: audora-music-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 25.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 78.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/audora-music/audora-music-2026-12-08T193254.png
security:
- kind: domain-security
  name: Audora Domain Security
  slug: audora-music-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: audora-music
tags:
- Music
- Distribution
- Promotion
- Independent Artists
- Company
website: https://audora.music/
---
