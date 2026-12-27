---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans/crayon-plans-pricing.yml
  - https://www.crayon.co/pricing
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Hosted Model Context Protocol server exposing a customer''s curated Crayon competitive intelligence — battlecards, win/loss stories, competitor profiles, objection handling and customer proof points — '
  name: Crayon Competitive Intelligence MCP Server
  slug: mcp-server
- description: Crayon markets a Content API (battlecards, win/loss stories, competitor profiles, objection handling, customer proof points) and an Answers API (structured real-time answers) for pulling curated compe
  name: Crayon Content and Answers API
  slug: content-answers-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/crayon/mcp/crayon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crayon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crayon/well-known/crayon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crayon-well-known.yml
- group: auth
  href: https://artifacts.apis.io/crayon/authentication/crayon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crayon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crayon/scopes/crayon-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crayon-scopes.yml
- group: design
  href: https://artifacts.apis.io/crayon/conventions/crayon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crayon-conventions.yml
- group: design
  href: https://artifacts.apis.io/crayon/conformance/crayon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crayon-conformance.yml
- group: design
  href: https://artifacts.apis.io/crayon/lifecycle/crayon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crayon-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/crayon/plans/crayon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crayon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crayon/rate-limits/crayon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crayon-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/crayon/packages/crayon-packages.yml
  title: ''
  type: Packages
  url: packages/crayon-packages.yml
- group: agent
  href: https://artifacts.apis.io/crayon/llms/crayon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crayon-llms.txt
- group: auth
  href: https://artifacts.apis.io/crayon/security/crayon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crayon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crayon.co
- group: company
  title: ''
  type: Blog
  url: https://www.crayon.co/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.crayon.co/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crayon.co/pricing
- group: start
  title: ''
  type: Login
  url: https://app.crayon.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crayon.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crayon.co/privacy
- group: build
  title: ''
  type: Integrations
  url: https://www.crayon.co/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crayon-co
- group: commercial
  href: https://artifacts.apis.io/crayon/terms/crayon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crayon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crayon/privacy/crayon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crayon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crayon/eligibility/crayon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crayon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crayon/ai-preferences/crayon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crayon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crayon/data-license/crayon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crayon-data-license.yml
created: '2026-05-11'
description: 'Crayon is a Boston-based competitive intelligence platform that automatically captures, analyzes and distributes competitor activity — website and pricing changes, product updates, social posts, news, reviews, job postings and review-site sentiment — and turns it into battlecards, competitor profiles, win/loss stories, objection handling and email digests for product marketing, sales enablement and go-to-market teams. Crayon AI adds automated summarization, dynamic battlecard updates and the 2026 ''Sparks'' feature, which reads a competitor''s strategic moves and writes them up for revenue teams. On 2026-09-04 Crayon shipped what it describes as the first competitive-intelligence MCP server, a hosted OAuth-protected Model Context Protocol endpoint that exposes a customer''s own curated Crayon content to Claude, ChatGPT, Glean, Microsoft Copilot, Google Gemini and internal Slack or Teams assistants. Crayon also markets a Content API and an Answers API, but publishes no developer
  portal, reference or machine-readable specification for either. NOTE: Crayon (crayon.co) is unrelated to Crayon Group ASA (crayon.com), the Norwegian Microsoft CSP.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crayon.png
layout: provider
mcp_servers:
- description: Crayon's hosted Model Context Protocol server, announced 2026-09-04 as the first competitive-intelligence MCP server. It exposes the competitive content a customer already manages in Crayon — battleca
  name: Crayon Competitive Intelligence MCP Server
  slug: crayon
modified: '2026-08-14'
name: Crayon
nav: Providers
network: true
overview: 'Crayon is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Competitive Intelligence, Market Intelligence, Sales Enablement, Battlecards, and Win-Loss Analysis.


  Crayon''s developer surface includes authentication, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Crayon Plans Pricing
  plan_count: 0
  slug: crayon-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Crayon Rate Limits
  slug: crayon-rate-limits
scopes:
- name: Crayon Scopes
  scope_count: 1
  slug: crayon-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 21.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.15
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crayon/crayon-2026-06-20T175221.png
security:
- kind: authentication
  name: Crayon Authentication
  slug: crayon-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Crayon Domain Security
  slug: crayon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crayon
tags:
- Competitive Intelligence
- Market Intelligence
- Sales Enablement
- Battlecards
- Win-Loss Analysis
- Product Marketing
- Artificial Intelligence
- MCP
website: https://www.crayon.co
---
