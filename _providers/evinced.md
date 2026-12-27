---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: bearer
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
    mcp_server: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.evinced.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.evinced.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.evinced.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.evinced.com/
- group: operate
  title: ''
  type: Support
  url: https://knowledge.evinced.com/
- group: company
  title: ''
  type: Blog
  url: https://www.evinced.com/blog
- group: start
  title: ''
  type: Login
  url: https://hub.evinced.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evinced.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evinced.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/evinced/mcp/evinced-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evinced-mcp.yml
- group: build
  href: https://artifacts.apis.io/evinced/packages/evinced-packages.yml
  title: ''
  type: Packages
  url: packages/evinced-packages.yml
- group: build
  href: https://artifacts.apis.io/evinced/packages/evinced-packages.yml
  title: ''
  type: SDKs
  url: packages/evinced-packages.yml
- group: auth
  href: https://artifacts.apis.io/evinced/authentication/evinced-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evinced-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evinced/security/evinced-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evinced-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evinced/llms/evinced-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evinced-llms.txt
- group: commercial
  href: https://artifacts.apis.io/evinced/terms/evinced-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evinced-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evinced/privacy/evinced-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evinced-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evinced/eligibility/evinced-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evinced-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/evinced/data-license/evinced-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evinced-data-license.yml
created: '2026-07-17'
description: Evinced is an AI-powered digital accessibility platform that automatically detects, clusters, tracks, and prevents accessibility (WCAG/ADA) issues across web and mobile applications. It ships developer-first automation SDKs for Selenium, Cypress, Playwright, WebdriverIO, TestCafe, Appium, Espresso, and XCUITest, plus Web and Mobile Model Context Protocol (MCP) servers that let AI coding agents (Cursor, Claude, VS Code, Continue) query accessibility advice and run automated remediation in-flow. Backed by Insight Partners, Evinced is used by Amazon, Capital One, Verizon, and Hyundai.
image: https://res.cloudinary.com/evinced-inc/image/upload/v1704822647/Evinced_logo_500x500_1_621d40d1d4.png
layout: provider
mcp_servers:
- description: Evinced publishes two first-party MCP servers that let AI coding agents (Cursor, Claude, VS Code, Continue) run Evinced's AI-powered accessibility analysis and remediation against web and mobile apps.
  name: evinced MCP Server
  slug: evinced-mcp-yml
modified: '2026-10-06'
name: evinced
nav: Providers
network: true
overview: 'evinced is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accessibility, Testing, Quality Assurance, and DevOps.


  evinced''s developer surface includes documentation, support, engineering blog, authentication, and 15 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.48
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 22.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evinced/evinced-2026-07-25T213804.png
security:
- kind: authentication
  name: evinced Authentication
  slug: evinced-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: evinced Domain Security
  slug: evinced-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: evinced
tags:
- Company
- Accessibility
- Testing
- Quality Assurance
- DevOps
- Web
- Mobile
- MCP
- SDK
- Artificial Intelligence
website: https://www.evinced.com/
---
