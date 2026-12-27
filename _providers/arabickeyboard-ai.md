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
  - authentication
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
api_count: 1
apis:
- description: ArabicKeyboard.ai provides a free online Arabic keyboard API accessible via its website.
  name: ArabicKeyboard API
  slug: arabickeyboard-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/arabickeyboard-ai/mcp/arabickeyboard-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arabickeyboard-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/arabickeyboard-ai/hosts/arabickeyboard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arabickeyboard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/arabickeyboard-ai/vendors/arabickeyboard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arabickeyboard-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arabickeyboard.ai/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arabickeyboard.ai/privacy
- group: auth
  href: https://artifacts.apis.io/arabickeyboard-ai/security/arabickeyboard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arabickeyboard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arabickeyboard.ai/
- group: commercial
  href: https://artifacts.apis.io/arabickeyboard-ai/terms/arabickeyboard-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arabickeyboard-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arabickeyboard-ai/privacy/arabickeyboard-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arabickeyboard-ai-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/arabickeyboard-ai/data-license/arabickeyboard-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arabickeyboard-ai-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Public website provides an Arabic keyboard tool but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://arabickeyboard.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: ArabicKeyboard.ai provides a free online Arabic keyboard that lets users type Arabic characters using an on-screen layout or by transliterating English letters. The tool supports multiple Arabic spellings, offers copy and save functionality, and includes features like diacritics, typing practice, games, and conversion utilities. It is accessible without installing any application, making Arabic typing instantly available to anyone worldwide.
image: https://arabickeyboard.ai/brand-mark.png
layout: provider
mcp_servers:
- description: Remote MCP server at arabickeyboard.ai.
  name: ArabicKeyboard.ai MCP Server
  slug: arabickeyboard-ai-mcp-yml
modified: '2026-11-01'
name: ArabicKeyboard.ai
nav: Providers
network: true
overview: ArabicKeyboard.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Arabic, Keyboard, Free, Online, and Typing.
random_paper: 26
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    conformance: unknown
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
screenshot: https://apis.io/screenshots/arabickeyboard-ai/arabickeyboard-ai-2026-12-08T192706.png
security:
- kind: authentication
  name: ArabicKeyboard.ai Authentication
  slug: arabickeyboard-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ArabicKeyboard.ai Domain Security
  slug: arabickeyboard-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: arabickeyboard-ai
tags:
- Arabic
- Keyboard
- Free
- Online
- Typing
website: https://arabickeyboard.ai/
---
