---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/beyond-wine/llms/beyond-wine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beyond-wine-llms.txt
- group: agent
  href: https://artifacts.apis.io/beyond-wine/mcp/beyond-wine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beyond-wine-mcp.yml
- group: other
  href: https://artifacts.apis.io/beyond-wine/hosts/beyond-wine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beyond-wine-hosts.yml
- group: other
  href: https://artifacts.apis.io/beyond-wine/vendors/beyond-wine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beyond-wine-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://beyond.wine/restaurants/press
- group: auth
  href: https://artifacts.apis.io/beyond-wine/security/beyond-wine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyond-wine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beyond.wine/
- group: docs
  title: ''
  type: APIReference
  url: https://beyond.wine/api/llm/manifest.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beyond.wine/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beyond.wine/privacy
- group: commercial
  title: ''
  type: DataLicense
  url: https://beyond.wine/data-license
- group: commercial
  href: https://artifacts.apis.io/beyond-wine/terms/beyond-wine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beyond-wine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beyond-wine/privacy/beyond-wine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beyond-wine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beyond-wine/eligibility/beyond-wine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beyond-wine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beyond-wine/ai-preferences/beyond-wine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beyond-wine-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beyond-wine/data-license/beyond-wine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beyond-wine-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation pages are rendered client‑side JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://beyond.wine
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: Beyond Wine is a reference platform for no‑low ABV specialty beverages, offering detailed producer profiles, beverage information, pairing guides, and restaurant programs. It serves as a canonical knowledge base for non‑alcoholic and low‑alcohol drinks, supporting fine‑dining establishments and consumers seeking alternatives to traditional wine.
image: https://beyond.wine/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at beyond.wine.
  name: Beyond Wine MCP Server
  slug: beyond-wine-mcp-yml
modified: '2026-11-02'
name: Beyond Wine
nav: Providers
network: true
overview: 'Beyond Wine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Non-Alcoholic, Specialty Drinks, and Knowledge Base.


  Beyond Wine''s developer surface includes API reference and 15 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Beyond Wine Domain Security
  slug: beyond-wine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beyond-wine
tags:
- Company
- Beverages
- Non-Alcoholic
- Specialty Drinks
- Knowledge Base
website: https://beyond.wine/
---
