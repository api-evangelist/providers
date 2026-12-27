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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://replenysh.com/
- group: agent
  href: https://artifacts.apis.io/replenysh/llms/replenysh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replenysh-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://replenysh.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.replenysh.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replenysh
- group: start
  title: ''
  type: Login
  url: https://app.replenysh.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://replenysh.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://replenysh.com/terms
- group: auth
  href: https://artifacts.apis.io/replenysh/security/replenysh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replenysh-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/replenysh/terms/replenysh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/replenysh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/replenysh/privacy/replenysh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/replenysh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/replenysh/eligibility/replenysh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/replenysh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/replenysh/ai-preferences/replenysh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/replenysh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/replenysh/data-license/replenysh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/replenysh-data-license.yml
created: '2026-07-17'
description: Replenysh is an enterprise circularity platform that runs circular supply chains for brands and recovery facilities. It routes, recovers, verifies, and optimizes material recovery flows across a network of 5,000+ partners, giving enterprises a single control layer for reverse logistics with audit-ready chain-of-custody, pricing, settlement, and compliance documentation. Customers include PepsiCo, Disney, Marriott, and Live Nation. Backed by Kindred Ventures and M13. Surfaced as a portfolio-lead stub and enriched via the API Evangelist pipeline.
image: https://replenysh.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.replenysh.com over HTTP.
  name: Replenysh MCP Server
  slug: replenysh
modified: '2026-07-20'
name: Replenysh
nav: Providers
network: true
overview: 'Replenysh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Circular Economy, Reverse Logistics, Recycling, and Supply Chain.


  Replenysh''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.43
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 15.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/replenysh/replenysh-2026-09-02T153457.png
security:
- kind: domain-security
  name: Replenysh Domain Security
  slug: replenysh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: replenysh
tags:
- Company
- Circular Economy
- Reverse Logistics
- Recycling
- Supply Chain
- Sustainability
- Materials
website: https://replenysh.com/
---
