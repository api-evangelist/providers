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
  - plans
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
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Read-only remote MCP server (streamable HTTP, no authentication) for ALUZZA MARINE: Japan boat, yacht, outboard and fishing-boat trade by partner country and year from Ministry of Finance trade statis'
  name: ALUZZA MARINE MCP Server
  slug: aluzza-marine-mcp
- description: 'Read-only remote MCP server (streamable HTTP, no authentication) for Yamagishi Sync Lab: same-job hourly wage ratios in Japan, the US, the UK, Germany and France from national wage statistics, and the'
  name: Yamagishi Sync Lab Wages and Business Risks MCP Server
  slug: wages-risk-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aluzza-jp/plans/aluzza-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aluzza-jp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aluzza-jp/conventions/aluzza-jp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aluzza-jp-conventions.yml
- group: design
  href: https://artifacts.apis.io/aluzza-jp/lifecycle/aluzza-jp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aluzza-jp-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/aluzza-jp/hosts/aluzza-jp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aluzza-jp-hosts.yml
- group: auth
  href: https://artifacts.apis.io/aluzza-jp/security/aluzza-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aluzza-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aluzza.jp/
- group: company
  title: ''
  type: About
  url: https://www.aluzza.jp/about/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aluzza.jp/data/
- group: operate
  title: ''
  type: Support
  url: https://www.aluzza.jp/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aluzza.jp/privacy/
- group: commercial
  title: ALUZZA MARINE privacy policy
  type: PrivacyPolicy
  url: https://marine.aluzza.jp/privacy/
- group: commercial
  title: Disclaimer (免責事項)
  type: TermsOfUse
  url: https://www.aluzza.jp/disclaimer/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.aluzza.jp/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://marine.aluzza.jp/mcp-info/
created: '2026-12-24'
description: Yamagishi Sync Lab is a small Japanese publisher of public-statistics tools that runs www.aluzza.jp and its sister site ALUZZA MARINE (marine.aluzza.jp). ALUZZA MARINE counts Japan's boat, yacht and outboard imports and exports from Ministry of Finance trade statistics (2011-2025), republishes JMA astronomical tide tables for Japanese ports and past monthly weather near ports, and serves them through a free, read-only remote MCP server. The main site compares town populations and competitor counts for store openings from Japanese government statistics, and runs a second free MCP server for same-job wage comparisons across Japan, the US, the UK, Germany and France and for business-risk disclosures of listed Japanese and US companies.
layout: provider
mcp_servers:
- description: Remote MCP server at marine.aluzza.jp over streamable HTTP; 8 tools listed.
  name: ALUZZA MARINE（日本の船の輸出入）
  slug: aluzza-marine
- description: Remote MCP server at www.aluzza.jp over streamable HTTP; 6 tools listed.
  name: Yamagishi Sync Lab 同じ仕事の時給の国くらべと、日米の会社の心配ごと
  slug: yamagishi-sync-lab-wages-risk
modified: '2026-12-24'
name: Yamagishi Sync Lab
nav: Providers
network: true
overview: 'Yamagishi Sync Lab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Open Data, Marine, and Tide Tables.


  Yamagishi Sync Lab''s developer surface includes documentation, support, pricing, and 11 more developer resources.'
plans:
- name: Yamagishi Sync Lab Plans Pricing
  plan_count: 1
  slug: aluzza-jp-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Yamagishi Sync Lab Rate Limits
  slug: aluzza-jp-rate-limits
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 13.3
      score: 13.3
      weight: 0.15
    base: 17.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yamagishi Sync Lab Domain Security
  slug: aluzza-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aluzza-jp
tags:
- Company
- MCP
- Open Data
- Marine
- Tide Tables
- Trade Statistics
- Japan
- Wages
- Statistics
website: https://aluzza.jp/
---
