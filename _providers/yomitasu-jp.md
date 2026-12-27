---
access_model:
  confidence: low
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 8.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/yomitasu-jp/mcp/yomitasu-jp-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/yomitasu-jp-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yomitasu-jp/llms/yomitasu-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yomitasu-jp-llms.txt
- group: other
  href: https://artifacts.apis.io/yomitasu-jp/hosts/yomitasu-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yomitasu-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/yomitasu-jp/vendors/yomitasu-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yomitasu-jp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yomitasu.jp/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yomitasu.jp/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yomitasu.jp/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.yomitasu.jp/news/
- group: start
  title: ''
  type: Login
  url: https://www.yomitasu.jp/login/
- group: auth
  href: https://artifacts.apis.io/yomitasu-jp/security/yomitasu-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yomitasu-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yomitasu.jp/
- group: commercial
  href: https://artifacts.apis.io/yomitasu-jp/terms/yomitasu-jp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yomitasu-jp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yomitasu-jp/privacy/yomitasu-jp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yomitasu-jp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yomitasu-jp/eligibility/yomitasu-jp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yomitasu-jp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yomitasu-jp/ai-preferences/yomitasu-jp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yomitasu-jp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yomitasu-jp/data-license/yomitasu-jp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yomitasu-jp-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No public API or developer documentation was found; all attempted contract URLs returned 404 or were unreachable.
  evidence:
  - status: 404
    url: https://www.yomitasu.jp/openapi.json
  - status: 0
    url: https://api.yomitasu.jp/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Yomitasu (https://www.yomitasu.jp/) offers a free service that transforms an entire website into an MCP (Machine‑Callable Page) server, enabling AI applications to read and interact with site content via a single instruction. Users can register sites, have AI answer questions, and retrieve page data without writing code. The platform emphasizes simplicity, free usage, and AI‑driven content extraction for Japanese‑language sites.
image: https://www.yomitasu.jp/images/og-default-v2.png
layout: provider
modified: '2026-10-29'
name: yomitasu-jp
nav: Providers
network: true
overview: 'yomitasu-jp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Website-Transformation, and Japanese.


  yomitasu-jp''s developer surface includes pricing and 15 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 26
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yomitasu-jp/yomitasu-jp-2026-11-03T150337.png
security:
- kind: authentication
  name: yomitasu-jp Authentication
  slug: yomitasu-jp-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: yomitasu-jp Domain Security
  slug: yomitasu-jp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yomitasu-jp
tags:
- Company
- Artificial Intelligence
- MCP
- Website-Transformation
- Japanese
website: https://yomitasu.jp/
---
