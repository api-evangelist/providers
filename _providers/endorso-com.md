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
  band: human-only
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
    mcp_registry_listing: listed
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/endorso-com/mcp/endorso-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/endorso-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/endorso-com/hosts/endorso-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/endorso-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/endorso-com/security/endorso-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endorso-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://endorso.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://endorso.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://endorso.com/en/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://endorso.com/en/mcp/
- group: agent
  href: https://artifacts.apis.io/endorso-com/mcp/endorso-com-mcp.json
  title: Endorso MCP Server
  type: MCPServer
  url: mcp/endorso-com-mcp.json
- group: commercial
  href: https://artifacts.apis.io/endorso-com/terms/endorso-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/endorso-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/endorso-com/privacy/endorso-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/endorso-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/endorso-com/eligibility/endorso-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/endorso-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/endorso-com/ai-preferences/endorso-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/endorso-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/endorso-com/data-license/endorso-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/endorso-com-data-license.yml
created: '2026-11-06'
description: Endorso is an affiliate marketing platform that lets users share links to products from online stores and earn commissions on qualifying purchases. Users can recommend products via WhatsApp, Instagram, TikTok, or X, and receive a share of the revenue once the store pays. The service is operated by Clickwise and supports multiple stores with varying commission rates, offering flexible payout options and a simple sign‑up process.
image: https://endorso.com/static/endorso/logo.png
layout: provider
mcp_servers:
- description: Public MCP server exposing tools to search stores and products without authentication.
  name: Endorso MCP Server
  slug: endorso-mcp-server
modified: '2026-11-06'
name: Endorso
nav: Providers
network: true
overview: Endorso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliates, E-Commerce, Marketing, Commissions, and Platform.
random_paper: 6
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.25
  coverage:
    artifact_dirs: 23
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
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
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
security:
- kind: authentication
  name: Endorso Authentication
  slug: endorso-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Endorso Domain Security
  slug: endorso-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: endorso-com
tags:
- Affiliates
- E-Commerce
- Marketing
- Commissions
- Platform
website: https://endorso.com/
---
