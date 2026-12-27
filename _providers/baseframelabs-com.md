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
api_count: 1
apis:
- description: Developer tools API suite documented at the ProjScan docs page.
  name: Baseframe Labs API
  slug: baseframe-labs-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/baseframelabs-com/security/baseframelabs-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/baseframelabs-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/baseframelabs-com/llms/baseframelabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baseframelabs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/baseframelabs-com/mcp/baseframelabs-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/baseframelabs-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/baseframelabs-com/well-known/baseframelabs-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/baseframelabs-com-security.txt
- group: auth
  href: https://artifacts.apis.io/baseframelabs-com/well-known/baseframelabs-com-baseframelabs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/baseframelabs-com-baseframelabs-security.txt
- group: agent
  href: https://artifacts.apis.io/baseframelabs-com/well-known/baseframelabs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/baseframelabs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/baseframelabs-com/hosts/baseframelabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baseframelabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/baseframelabs-com/vendors/baseframelabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/baseframelabs-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/abhiyoheswaran1
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.baseframelabs.com/apps/projscan/changelog
- group: auth
  href: https://artifacts.apis.io/baseframelabs-com/security/baseframelabs-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/baseframelabs-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/baseframelabs-com/security/baseframelabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baseframelabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baseframelabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.baseframelabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.baseframelabs.com/apps/projscan/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.baseframelabs.com/apps/projscan/docs
- group: operate
  title: ''
  type: Support
  url: https://www.baseframelabs.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baseframelabs.com/apps/nightmark/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baseframelabs.com/privacy
- group: commercial
  href: https://artifacts.apis.io/baseframelabs-com/terms/baseframelabs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baseframelabs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baseframelabs-com/privacy/baseframelabs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baseframelabs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baseframelabs-com/eligibility/baseframelabs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baseframelabs-com-eligibility.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation pages are served as a JavaScript single-page app, preventing machine‑readable extraction of an OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.baseframelabs.com/apps/projscan/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Baseframe Labs is an independent software studio focused on developer tools. It builds local, deterministic tools that surface the real state of a codebase, enabling trust in code changes. The studio offers a suite of products including ProjScan, AgentLoopKit, AgentFlight, VerisKit, TokenTrace, Swiss Auto Data, EndpointOS, CampaignPacks, Nightmark, and SparkPath, providing market data, API infrastructure, and daily utilities for engineers.
image: https://www.baseframelabs.com/opengraph-image?e1aa2bdc551ad0c7
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.baseframelabs.com.
  name: baseframelabs-com MCP Server
  slug: baseframelabs-com-mcp-yml
modified: '2026-10-30'
name: baseframelabs-com
nav: Providers
network: true
overview: 'baseframelabs-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Software Studio, Independent, and Open Source.


  baseframelabs-com''s developer surface includes changelog, documentation, getting-started guide, support, and 18 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 23.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.75
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baseframelabs-com/baseframelabs-com-2026-11-03T121546.png
security:
- kind: domain-security
  name: baseframelabs-com Domain Security
  slug: baseframelabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: baseframelabs-com Vulnerability Disclosure
  slug: baseframelabs-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: baseframelabs-com
tags:
- Company
- Developer Tools
- Software Studio
- Independent
- Open Source
website: https://baseframelabs.com/
---
