---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 19.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Short link creation and earnings API as documented
  name: KooLink API
  slug: koolink
- description: 'KooLink API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: KooLink API
  slug: kool-ink-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/kool-ink/rules/kool-ink-rules.yml
  title: ''
  type: Spectral
  url: rules/kool-ink-rules.yml
- group: design
  href: https://artifacts.apis.io/kool-ink/json-ld/kool-ink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kool-ink-context.jsonld
- group: design
  href: https://artifacts.apis.io/kool-ink/vocabulary/kool-ink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kool-ink-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kool-ink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kool-ink/data-model/kool-ink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kool-ink-data-model.yml
- group: design
  href: https://artifacts.apis.io/kool-ink/conformance/kool-ink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kool-ink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kool-ink/llms/kool-ink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kool-ink-llms.txt
- group: agent
  href: https://artifacts.apis.io/kool-ink/mcp/kool-ink-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kool-ink-mcp.yml
- group: other
  href: https://artifacts.apis.io/kool-ink/hosts/kool-ink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kool-ink-hosts.yml
- group: other
  href: https://artifacts.apis.io/kool-ink/vendors/kool-ink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kool-ink-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://kool.ink/blog
- group: auth
  href: https://artifacts.apis.io/kool-ink/security/kool-ink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kool-ink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kool.ink/
- group: docs
  title: ''
  type: Documentation
  url: https://kool.ink/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://kool.ink/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://kool.ink/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://kool.ink/payout-rates
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kool.ink/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kool.ink/privacy
- group: operate
  title: ''
  type: Support
  url: https://kool.ink/contact
coverage:
  checked: '2026-11-14'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://kool.ink/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: KooLink provides free, unlimited short links that require no signup. Users can create short URLs instantly and earn revenue through a Creator Earning Programme that pays a flat rate per 1,000 valid views. The platform emphasizes transparency, with no hidden tiers, and offers analytics, country and device breakdowns for each link. It targets creators, publishers, and anyone with web traffic, enabling them to monetize their audience without complex contracts.
image: https://kool.ink/opengraph-image?7839093fdfcbfcc3
json_schemas:
- name: GetApiV1LinksResponse
  property_count: 1
  slug: kool-ink-get-api-v1-links-response
- name: PostApiV1ShortenRequest
  property_count: 2
  slug: kool-ink-post-api-v1-shorten-request
- name: PostApiV1ShortenResponse
  property_count: 5
  slug: kool-ink-post-api-v1-shorten-response
jsonld:
- class_count: 3
  name: Kool Ink Context
  property_count: 8
  slug: kool-ink-context
layout: provider
mcp_servers:
- description: Remote MCP server at kool.ink.
  name: KooLink MCP Server
  slug: kool-ink-mcp-yml
modified: '2026-11-13'
name: KooLink
nav: Providers
network: true
overview: 'KooLink is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include URL Shortening, Free, No Sign Up, and Creator Earnings.


  The KooLink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KooLink''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, support, and 14 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: KooLink API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: kool-ink-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 27.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.13
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 41.2
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kool-ink/kool-ink-2026-12-08T223336.png
security:
- kind: domain-security
  name: KooLink Domain Security
  slug: kool-ink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kool-ink
tags:
- URL Shortening
- Free
- No Sign Up
- Creator Earnings
website: https://kool.ink/
---
