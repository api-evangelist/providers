---
access_model:
  confidence: high
  label: Quote-only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://spotwise.ai/faq
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'The product Model Context Protocol server for Spotwise aOS — the surface an agent connects to in order to reach Spotwise ad detections, leads, contacts and workflows. Streamable HTTP transport. Every '
  name: Spotwise Remote MCP
  slug: spotwise-remote-mcp
- description: A second remote Model Context Protocol server, over the Spotwise marketing site's Payload CMS content. OAuth 2.0 bearer required. It is the only Spotwise surface that declares product-shaped OAuth sco
  name: Spotwise CMS MCP
  slug: spotwise-cms-mcp
- description: 'Payload CMS 3 REST API behind spotwise.ai. Published-content collections answer anonymously — posts, news, pages, media, categories, forms, search, redirects and insights — with page/limit pagination '
  name: Spotwise Content API
  slug: spotwise-content-api
- description: Live GraphQL endpoint served by the same Payload instance. POST only; GET returns 405. Anonymous queries against published content succeed. Introspection is disabled and no SDL is published, so the sc
  name: Spotwise Content GraphQL
  slug: spotwise-content-graphql
artifact_total: 11
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://spotwise.ai/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://spotwise.ai
- group: company
  title: ''
  type: Blog
  url: https://spotwise.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://spotwise.ai/faq
- group: start
  title: ''
  type: Login
  url: https://app.spotwise.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spotwise.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spotwise.ai/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpotwiseAI
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spotwise.ai/
- group: auth
  href: https://artifacts.apis.io/spotwise-inc/security/spotwise-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spotwise-inc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spotwise-inc/security/spotwise-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotwise-inc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spotwise-inc/security/spotwise-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spotwise-inc-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/spotwise-inc/well-known/spotwise-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spotwise-inc-well-known.yml
- group: agent
  href: https://artifacts.apis.io/spotwise-inc/mcp/spotwise-inc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spotwise-inc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/spotwise-inc/authentication/spotwise-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spotwise-inc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spotwise-inc/scopes/spotwise-inc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spotwise-inc-scopes.yml
- group: design
  href: https://artifacts.apis.io/spotwise-inc/lifecycle/spotwise-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spotwise-inc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spotwise-inc/conformance/spotwise-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spotwise-inc-conformance.yml
- group: design
  href: https://artifacts.apis.io/spotwise-inc/errors/spotwise-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spotwise-inc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spotwise-inc/conventions/spotwise-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spotwise-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/spotwise-inc/data-model/spotwise-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spotwise-inc-data-model.yml
- group: design
  href: https://artifacts.apis.io/spotwise-inc/components/spotwise-inc-components.yml
  title: ''
  type: Components
  url: components/spotwise-inc-components.yml
- group: build
  href: https://artifacts.apis.io/spotwise-inc/packages/spotwise-inc-packages.yml
  title: ''
  type: Packages
  url: packages/spotwise-inc-packages.yml
- group: commercial
  href: https://artifacts.apis.io/spotwise-inc/plans/spotwise-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spotwise-inc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spotwise-inc/rate-limits/spotwise-inc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spotwise-inc-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/spotwise-inc/llms/spotwise-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spotwise-inc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/spotwise-inc/terms/spotwise-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spotwise-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spotwise-inc/privacy/spotwise-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spotwise-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spotwise-inc/eligibility/spotwise-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spotwise-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spotwise-inc/ai-preferences/spotwise-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spotwise-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spotwise-inc/data-license/spotwise-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spotwise-inc-data-license.yml
created: '2026-07-17'
description: Spotwise is an agentic operating system for broadcast media that detects advertising across radio, TV, podcasts, and streaming audio in real time, converts that ad-play data into qualified sales leads with decision-maker enrichment, and automates the outreach and CRM workflows that sell against it. Built by broadcasters and backed by 500 Global, the platform packages products including Spotwise aOS, the Spotty conversational copilot, Spotwise Intelligence, Lead-list, Contact Finder, Monitors & Signals, and Skills for ad-sales and commercial-leadership teams across 14 countries. Spotwise ships two OAuth-protected remote Model Context Protocol servers — a product server at app.spotwise.ai/api/mcp and a content server at spotwise.ai/api/mcp — each advertised by RFC 8414 and RFC 9728 metadata documents, plus a publicly readable Payload CMS REST and GraphQL content API on spotwise.ai. It publishes no OpenAPI, no developer portal, no API reference and no SDK, so the product surface
  its own launch announcement calls "an open API and a Model Context Protocol server" cannot be planned against without an account.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spotwise-inc.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.spotwise.ai.
  name: Spotwise Model Context Protocol servers
  slug: spotwise-model-context-protocol-servers
modified: '2026-10-06'
name: Spotwise
nav: Providers
network: true
overview: 'Spotwise is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Broadcast Media, Advertising, Media Monitoring, and Sales Intelligence.


  Spotwise''s developer surface includes engineering blog, support, authentication, and 28 more developer resources.'
plans:
- name: Spotwise Plans Pricing
  plan_count: 0
  slug: spotwise-inc-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Spotwise Rate Limits
  slug: spotwise-inc-rate-limits
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    base: 27.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.08
  coverage:
    artifact_dirs: 26
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 80.0
    operational_transparency: 26.2
  previous_composite: 31.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spotwise-inc/spotwise-inc-2026-09-02T160602.png
security:
- kind: authentication
  name: Spotwise Authentication
  slug: spotwise-inc-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Spotwise Domain Security
  slug: spotwise-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spotwise Vulnerability Disclosure
  slug: spotwise-inc-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Spotwise Trust Center
  slug: spotwise-inc-trust-center
  summary_line: trust center published
slug: spotwise-inc
tags:
- Company
- Broadcast Media
- Advertising
- Media Monitoring
- Sales Intelligence
- Lead Generation
- Artificial Intelligence
- Radio
- MCP
- Agents
- Attribution
website: https://spotwise.ai
---
