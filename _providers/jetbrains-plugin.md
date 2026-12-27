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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: JetBrains Marketplace Agentic Access
  operation_count: 3
  slug: jetbrains-plugin-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: REST API for listing available plugins, uploading new plugin builds, and downloading plugin updates from the JetBrains Marketplace. Permanent tokens are issued from the My Tokens tab in the marketplac
  name: JetBrains Marketplace API
  slug: marketplace-api
- baseURL: https://plugins.jetbrains.com
  baseurl_source: spec
  description: The Plugins API from JetBrains Marketplace — 2 operation(s) for plugins.
  name: JetBrains Marketplace Plugins API
  slug: jetbrains-plugin-plugins-api
- baseURL: https://plugins.jetbrains.com
  baseurl_source: spec
  description: The Updates API from JetBrains Marketplace — 1 operation(s) for updates.
  name: JetBrains Marketplace Updates API
  slug: jetbrains-plugin-updates-api
artifact_total: 11
collections:
- collection_type: open
  name: JetBrains Marketplace Plugins API
  slug: open-jetbrains-plugin-plugins-api
- collection_type: open
  name: JetBrains Marketplace Plugins Updates API
  slug: open-jetbrains-plugin-updates-api
- collection_type: open
  name: JetBrains Marketplace API
  slug: open-jetbrains-plugin
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.jetbrains.com/feed/
- group: agent
  href: https://artifacts.apis.io/jetbrains-plugin/agentic-access/jetbrains-plugin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jetbrains-plugin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jetbrains-plugin/security/jetbrains-plugin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jetbrains-plugin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jetbrains-plugin/security/jetbrains-plugin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetbrains-plugin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jetbrains-plugin/authentication/jetbrains-plugin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jetbrains-plugin-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/jetbrains-marketplace
- group: company
  title: ''
  type: Website
  url: https://plugins.jetbrains.com
- group: docs
  title: ''
  type: Documentation
  url: https://plugins.jetbrains.com/docs/marketplace/about-marketplace.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plugins.jetbrains.com/developers/marketplace
- group: docs
  title: ''
  type: GitHub Documentation
  url: https://github.com/JetBrains/marketplace-docs
- group: start
  title: ''
  type: Signup
  url: https://account.jetbrains.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://plugins.jetbrains.com/legal/marketplace-paid-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/educational-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/aspire-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/nopressure-grok-bot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/spectrum-agent-plugins
created: '2026-05-11'
description: JetBrains Marketplace is the official plugin and theme distribution platform for JetBrains IDEs including IntelliJ IDEA, PyCharm, WebStorm, PhpStorm, GoLand, Rider, and other IntelliJ Platform products. The marketplace hosts thousands of free and paid plugins that extend IDE functionality with new languages, frameworks, tools, themes, and integrations. JetBrains Marketplace provides REST APIs for listing plugins, uploading new plugin builds, and downloading plugin updates programmatically.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jetbrains-plugin.png
layout: provider
modified: '2026-10-06'
name: JetBrains Marketplace
nav: Providers
network: true
overview: 'JetBrains Marketplace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Plugins API, Updates API, and 1 more. Tagged areas include Plugins, IDE, Marketplace, Developer Tools, and JetBrains.


  The JetBrains Marketplace catalog on APIs.io includes 1 Spectral governance ruleset.


  JetBrains Marketplace''s developer surface includes authentication, documentation, signup flow, pricing, and 12 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: JetBrains Marketplace API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: jetbrains-plugin-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 36.5
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jetbrains-plugin/jetbrains-plugin-2026-06-20T183726.png
security:
- kind: authentication
  name: JetBrains Marketplace Authentication
  slug: jetbrains-plugin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: JetBrains Marketplace Domain Security
  slug: jetbrains-plugin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JetBrains Marketplace Vulnerability Disclosure
  slug: jetbrains-plugin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jetbrains-plugin
tags:
- Plugins
- IDE
- Marketplace
- Developer Tools
- JetBrains
- IntelliJ
website: https://plugins.jetbrains.com
---
