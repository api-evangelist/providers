---
access_model:
  confidence: high
  label: Trial with sales-assisted onboarding
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://motionapp.com/pricing
  - https://help.motionapp.com/en/articles/14315735-motion-mcp
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 11.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Motion's official hosted remote MCP server. Read-only, OAuth 2.0 gated, and documented with 13 tools across six categories — auth context, creative performance (ranked creatives, AI creative summaries
  name: Motion MCP
  slug: motion-mcp
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://motionapp.com
- group: agent
  href: https://artifacts.apis.io/motion/llms/motion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motion-llms.txt
- group: auth
  href: https://artifacts.apis.io/motion/security/motion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motion-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/motion/mcp/motion-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/motion-mcp.yml
- group: agent
  href: https://artifacts.apis.io/motion/well-known/motion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motion-well-known.yml
- group: auth
  href: https://artifacts.apis.io/motion/authentication/motion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/motion-authentication.yml
- group: auth
  href: https://artifacts.apis.io/motion/scopes/motion-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/motion-scopes.yml
- group: design
  href: https://artifacts.apis.io/motion/conventions/motion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/motion-conventions.yml
- group: design
  href: https://artifacts.apis.io/motion/errors/motion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/motion-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/motion/rate-limits/motion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/motion-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/motion/conformance/motion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/motion-conformance.yml
- group: design
  href: https://artifacts.apis.io/motion/lifecycle/motion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/motion-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.motionapp.com/
- group: commercial
  href: https://artifacts.apis.io/motion/plans/motion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motion-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/motion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.motionapp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.motionapp.com/en/articles/14315735-motion-mcp
- group: company
  title: ''
  type: Blog
  url: https://motionapp.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.motionapp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://motionapp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://projects.motionapp.com/signup
- group: start
  title: ''
  type: Login
  url: https://projects.motionapp.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motionapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motionapp.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://motionapp.com/releases
- group: operate
  href: https://artifacts.apis.io/motion/changelog/motion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/motion-changelog.yml
- group: build
  title: ''
  type: Integrations
  url: https://motionapp.com/integrations
- group: operate
  title: ''
  type: FAQ
  url: https://motionapp.com/faq
- group: other
  title: ''
  type: Glossary
  url: https://motionapp.com/glossary
- group: commercial
  href: https://artifacts.apis.io/motion/terms/motion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/motion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/motion/privacy/motion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/motion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/motion/eligibility/motion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/motion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/motion/ai-preferences/motion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/motion-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/motion/data-license/motion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/motion-data-license.yml
created: '2026-07-17'
description: Motion is a creative analytics platform for performance marketing and creative teams, headquartered in Toronto and founded in 2021 by Reza Khadjavi, Alexander Sloan, and David Berglas. Motion connects a brand's Meta, TikTok, YouTube, and LinkedIn ad accounts — plus Google Analytics 4 and Northbeam attribution — into a single command center where marketers and agencies identify which creative elements drive performance, run comparative and launch analysis, auto-tag ads with AI across multiple dimensions, and research competitor ads via its Inspo tool. The company also offers Runneth by Motion, an AI layer for marketing. Motion serves 2,100+ teams analyzing over $14B in annual ad spend and is backed by Threshold Ventures, Inovia Capital, Headline, Abstract Ventures, and Sugar Capital. Motion publishes no REST API, OpenAPI, GraphQL endpoint or webhook surface; its one machine-callable product is the Motion MCP server at https://projects.motionapp.com/mcp, a read-only OAuth 2.0
  Model Context Protocol server exposing 13 documented tools over creative performance, video transcripts, AI tags, demographics, saved reports and the Inspo competitor ad library to Claude, ChatGPT, Cursor and any MCP client.
image: https://cdn.prod.website-files.com/61ba3b439a672312697272c7/68e427f46591f0bafce36ab7_motion_meta_2025.jpg
layout: provider
mcp_servers:
- description: Motion's official hosted, remote MCP server. It exposes Motion Creative Analytics — ad creative performance, AI-generated creative summaries and video transcripts, demographic breakdowns, workspace br
  name: Motion MCP
  slug: motion-mcp
modified: '2026-08-12'
name: Motion
nav: Providers
network: true
overview: 'Motion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creative Analytics, Advertising, Marketing Analytics, and Performance Marketing.


  Motion''s developer surface includes authentication, documentation, API reference, engineering blog, support, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Motion Plans Pricing
  plan_count: 4
  slug: motion-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Motion Rate Limits
  slug: motion-rate-limits
scopes:
- name: Motion Scopes
  scope_count: 11
  slug: motion-scopes
  summary_line: 11 scopes
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 33.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.86
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 36.6
    discoverability: 71.7
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motion/motion-2026-08-07T184326.png
security:
- kind: authentication
  name: Motion Authentication
  slug: motion-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Motion Domain Security
  slug: motion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: motion-competitor-teardown
  slug: motion-competitor-teardown
  url: https://artifacts.apis.io/motion/skills/motion-competitor-teardown.md
- name: motion-creative-brief-from-data
  slug: motion-creative-brief-from-data
  url: https://artifacts.apis.io/motion/skills/motion-creative-brief-from-data.md
- name: motion-creative-performance-review
  slug: motion-creative-performance-review
  url: https://artifacts.apis.io/motion/skills/motion-creative-performance-review.md
slug: motion
tags:
- Company
- Creative Analytics
- Advertising
- Marketing Analytics
- Performance Marketing
- Ad Reporting
- Creative Strategy
- Software-as-a-Service
- MCP
- Agent Surface
website: https://motionapp.com
---
