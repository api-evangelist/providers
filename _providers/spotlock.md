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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.spotlock.co
- group: company
  title: ''
  type: About
  url: https://www.spotlock.co/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.spotlock.co/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spotlock.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spotlock.co/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/87383140
- group: agent
  href: https://artifacts.apis.io/spotlock/mcp/spotlock-mcp.yml
  title: Spotlock Wix Site MCP
  type: MCPServer
  url: mcp/spotlock-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spotlock/llms/spotlock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spotlock-llms.txt
- group: auth
  href: https://artifacts.apis.io/spotlock/security/spotlock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotlock-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/spotlock/terms/spotlock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spotlock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spotlock/privacy/spotlock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spotlock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spotlock/eligibility/spotlock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spotlock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spotlock/ai-preferences/spotlock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spotlock-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spotlock/data-license/spotlock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spotlock-data-license.yml
created: '2026-07-17'
description: Spotlock is a commodity risk management platform that helps organizations monitor, manage, and mitigate exposure to raw-material price volatility. It lets businesses track material exposures across inventory, customer contracts, and supplier commitments, set company-wide risk policies, and execute optimized hedging strategies — enabling fixed-price long-term contracts, profit margin protection, hedge accounting treatment, framework/agreement pricing, and global price intelligence for sectors such as construction and infrastructure, metal service centers and distribution, manufacturing and fabrication, automotive, energy, and transportation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spotlock.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.spotlock.co over HTTP; 7 tools listed.
  name: Spotlock Wix Site MCP
  slug: spotlock
modified: '2026-07-21'
name: Spotlock
nav: Providers
network: true
overview: 'Spotlock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commodity Risk Management, Hedging, Risk Management, and Commodities.


  Spotlock''s developer surface includes support and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.33
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/spotlock/spotlock-2026-09-02T160554.png
security:
- kind: domain-security
  name: Spotlock Domain Security
  slug: spotlock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spotlock
tags:
- Company
- Commodity Risk Management
- Hedging
- Risk Management
- Commodities
- Procurement
- Price Intelligence
- Fintech
- Construction
- Manufacturing
website: https://www.spotlock.co
---
