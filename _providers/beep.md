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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.justbeepit.com/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://justbeepit.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.justbeepit.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.justbeepit.com/auth?active=signup
- group: start
  title: ''
  type: Login
  url: https://web.justbeepit.com/auth
- group: operate
  title: ''
  type: Support
  url: https://help.justbeepit.com/
- group: company
  title: ''
  type: Blog
  url: https://www.justbeepit.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.justbeepit.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.justbeepit.com/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.justbeepit.com/eusa-terms-of-use
- group: agent
  href: https://artifacts.apis.io/beep/mcp/beep-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beep-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beep/llms/beep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beep-llms.txt
- group: auth
  href: https://artifacts.apis.io/beep/security/beep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beep-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/beep/terms/beep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beep/privacy/beep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beep/eligibility/beep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beep-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beep/ai-preferences/beep-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beep-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beep/data-license/beep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beep-data-license.yml
created: '2026-07-17'
description: Beep (Just Beep It!) is a visual feedback and web collaboration platform that helps teams review live websites, report bugs, run user testing, and collect ideas directly on the page. Delivered primarily as a browser extension, it lets users annotate any web page, leave comments, attach files, and record their screen so feedback moves faster and projects ship sooner. The product targets agencies, product teams, and builders, offers a free tier plus a paid SuperBeeper plan and enterprise pricing, and is built on Wix. It exposes no bespoke developer REST API, but its Wix-powered site publishes an llms.txt and a public Wix Site MCP endpoint for agentic AI access. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network.
image: https://static.wixstatic.com/media/40f9cb_6f4f76340b2b4f9d93a0e87d1d6913d6~mv2.png/v1/fill/w_1152,h_648,al_c/40f9cb_6f4f76340b2b4f9d93a0e87d1d6913d6~mv2.png
layout: provider
mcp_servers:
- description: Wix Site MCP endpoint for justbeepit.com. A hosted, unauthenticated Model Context Protocol server exposing this Wix-powered site's live business details, search, and Wix business-solution APIs to AI a
  name: Beep MCP Server
  slug: just-beep-it-site-mcp
modified: '2026-10-06'
name: Beep
nav: Providers
network: true
overview: 'Beep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Feedback, Bug Reporting, and Website Review.


  Beep''s developer surface includes pricing, signup flow, support, engineering blog, and 14 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.17
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/beep/beep-2026-07-25T202635.png
security:
- kind: domain-security
  name: Beep Domain Security
  slug: beep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beep
tags:
- Company
- Collaboration
- Feedback
- Bug Reporting
- Website Review
- Productivity
- Browser Extension
- MCP
website: https://justbeepit.com
---
