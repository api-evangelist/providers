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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/arcana/llms/arcana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcana-llms.txt
- group: agent
  href: https://artifacts.apis.io/arcana/mcp/arcana-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcana-mcp.yml
- group: auth
  href: https://artifacts.apis.io/arcana/well-known/arcana-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcana-help-security.txt
- group: agent
  href: https://artifacts.apis.io/arcana/well-known/arcana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcana-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcana/hosts/arcana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcana-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcana/vendors/arcana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcana-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arcana.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.arcana.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arcana.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.arcana.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.arcana.io/
- group: auth
  href: https://artifacts.apis.io/arcana/security/arcana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arcana.io/
- group: commercial
  href: https://artifacts.apis.io/arcana/terms/arcana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arcana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arcana/privacy/arcana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arcana/eligibility/arcana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arcana-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arcana/ai-preferences/arcana-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arcana-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arcana/data-license/arcana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arcana-data-license.yml
coverage:
  checked: 2026-09-25
  detail: Documentation is only available as markdown pages without a machine‑readable spec.
  evidence:
  - status: 200
    url: https://help.arcana.io/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-25'
description: Arcana provides portfolio intelligence solutions for hedge funds and asset managers, offering tools for portfolio construction, performance attribution, risk management, research, and mock portfolio tracking. Their platform enables systematic performance improvement, real‑time risk analysis, and integrated research knowledge bases, targeting institutional investors seeking advanced analytics and operational efficiency.
image: https://cdn.prod.website-files.com/678a5c827d7385f94755baf7/6a909fde79d2d809300c91f6_Arcana%20%7C%20Portfolio%20Intelligence%20for%20Hedge%20Funds%20%26%20Asset%20Managers.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.arcana.io.
  name: Arcana MCP Server
  slug: arcana-mcp-yml
modified: '2026-09-25'
name: Arcana
nav: Providers
network: true
overview: 'Arcana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Portfolio Management, Hedge Funds, Asset Management, and Analytics.


  Arcana''s developer surface includes support, documentation, and 16 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 9.5
  previous_composite: 19.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcana/arcana-2026-10-11T100147.png
security:
- kind: domain-security
  name: Arcana Domain Security
  slug: arcana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arcana
tags:
- Fintech
- Portfolio Management
- Hedge Funds
- Asset Management
- Analytics
website: https://www.arcana.io/
---
