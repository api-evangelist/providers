---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ScreenshotOne Agentic Access
  operation_count: 5
  slug: screenshotone-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 3
apis:
- baseURL: https://api.screenshotone.com
  baseurl_source: spec
  description: The Account API from ScreenshotOne — 1 operation(s) for account.
  name: ScreenshotOne Account API
  slug: screenshotone-account-api
- baseURL: https://api.screenshotone.com
  baseurl_source: spec
  description: The Animations API from ScreenshotOne — 1 operation(s) for animations.
  name: ScreenshotOne Animations API
  slug: screenshotone-animations-api
- baseURL: https://api.screenshotone.com
  baseurl_source: spec
  description: The Screenshots API from ScreenshotOne — 1 operation(s) for screenshots.
  name: ScreenshotOne Screenshots API
  slug: screenshotone-screenshots-api
artifact_total: 17
collections:
- collection_type: open
  name: ScreenshotOne Account API
  slug: open-screenshotone-account-api
- collection_type: open
  name: ScreenshotOne Account Animations API
  slug: open-screenshotone-animations-api
- collection_type: open
  name: ScreenshotOne Account Screenshots API
  slug: open-screenshotone-screenshots-api
- collection_type: open
  name: ScreenshotOne API
  slug: open-screenshotone
common:
- group: commercial
  href: https://artifacts.apis.io/screenshotone/plans/screenshotone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenshotone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/screenshotone/rate-limits/screenshotone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/screenshotone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/screenshotone/finops/screenshotone-finops.yml
  title: ''
  type: FinOps
  url: finops/screenshotone-finops.yml
- group: agent
  href: https://artifacts.apis.io/screenshotone/agentic-access/screenshotone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/screenshotone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/screenshotone/security/screenshotone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenshotone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/screenshotone/authentication/screenshotone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/screenshotone-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/screenshotone
- group: company
  title: ''
  type: Website
  url: https://screenshotone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://screenshotone.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/screenshotone
- group: start
  title: ''
  type: Signup
  url: https://screenshotone.com/
- group: build
  title: ''
  type: Integrations
  url: https://screenshotone.com/integrations/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/screenshotone/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/screenshotone/skills
- group: company
  title: ''
  type: Blog
  url: https://screenshotone.com/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/screenshotone/screenshotone-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/screenshotone/screenshotone-rakazo-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/screenshotone/screenshotone-claude-plugin
created: '2026-03-16'
description: ScreenshotOne is a screenshot API for developers that provides fast and reliable website screenshot rendering. The API supports GET and POST requests over HTTPS and enables capture of screenshots in PNG, JPEG, WebP, GIF and other formats with customizable rendering options including screen size, dark mode, ad blocking, and metadata extraction.
finops:
- has_sources: false
  method: generated
  name: ScreenshotOne Finops
  primary_unit: request
  service_category: API
  slug: screenshotone-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/screenshotone.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.screenshotone.com over HTTP.
  name: ScreenshotOne MCP Server
  slug: screenshotone
modified: '2026-05-19'
name: ScreenshotOne
nav: Providers
network: true
overview: 'ScreenshotOne is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Account API, Animations API, and Screenshots API. Tagged areas include Image, Screenshots, and Web Rendering.


  The ScreenshotOne catalog on APIs.io includes 1 Spectral governance ruleset.


  ScreenshotOne''s developer surface includes authentication, documentation, signup flow, engineering blog, and 14 more developer resources.'
plans:
- name: ScreenshotOne Plans Pricing
  plan_count: 3
  slug: screenshotone-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: ScreenshotOne Rate Limits
  slug: screenshotone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ScreenshotOne API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 1
  slug: screenshotone-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 41.2
    discoverability: 63.3
    operational_transparency: 11.9
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/screenshotone/screenshotone-2026-06-20T193605.png
security:
- kind: authentication
  name: ScreenshotOne Authentication
  slug: screenshotone-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: ScreenshotOne Domain Security
  slug: screenshotone-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: screenshotone-website-screenshot
  slug: screenshotone-website-screenshot
slug: screenshotone
tags:
- Image
- Screenshots
- Web Rendering
website: https://screenshotone.com/
---
