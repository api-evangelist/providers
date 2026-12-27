---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marketing-partner REST API for MyRealTrip. Search flights (domestic and international, lowest-fare calendars), accommodations, and tours/tickets; generate trackable MyLink short URLs; and retrieve rev
  name: MyRealTrip Partner API
  slug: myrealtrip-partner-api
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.myrealtrip.com/rss/
- group: company
  title: ''
  type: Website
  url: https://www.myrealtrip.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.myrealtrip.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.myrealtrip.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.myrealtrip.com/#gettingstarted
- group: operate
  title: ''
  type: Support
  url: https://support.myrealtrip.com/inquiry
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/myrealtrip
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auth.myrealtrip.com/terms/policyAgreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auth.myrealtrip.com/terms/common/privacy
- group: start
  title: ''
  type: SignUp
  url: https://partner.myrealtrip.com/welcome
- group: agent
  href: https://artifacts.apis.io/my-real-trip/llms/my-real-trip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/my-real-trip-llms.txt
- group: agent
  href: https://artifacts.apis.io/my-real-trip/mcp/my-real-trip-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/my-real-trip-mcp.yml
- group: auth
  href: https://artifacts.apis.io/my-real-trip/authentication/my-real-trip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/my-real-trip-authentication.yml
- group: design
  href: https://artifacts.apis.io/my-real-trip/conventions/my-real-trip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/my-real-trip-conventions.yml
- group: design
  href: https://artifacts.apis.io/my-real-trip/errors/my-real-trip-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/my-real-trip-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/my-real-trip/rate-limits/my-real-trip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/my-real-trip-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/my-real-trip/lifecycle/my-real-trip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/my-real-trip-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/my-real-trip/sandbox/my-real-trip-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/my-real-trip-sandbox.yml
- group: design
  href: https://artifacts.apis.io/my-real-trip/conformance/my-real-trip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/my-real-trip-conformance.yml
- group: auth
  href: https://artifacts.apis.io/my-real-trip/security/my-real-trip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/my-real-trip-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/my-real-trip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/my-real-trip/privacy/my-real-trip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/my-real-trip-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/my-real-trip/terms/my-real-trip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/my-real-trip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/my-real-trip/eligibility/my-real-trip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/my-real-trip-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/my-real-trip/ai-preferences/my-real-trip-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/my-real-trip-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/my-real-trip/data-license/my-real-trip-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/my-real-trip-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/myrealtrip/claude-code-camp
created: '2026-07-17'
description: My Real Trip (마이리얼트립) is South Korea's largest online travel platform, founded in 2012, selling flights, stays, tours, tickets, and activities across 680+ cities in 80+ countries to roughly 5 million monthly active users. For developers it publishes a Partner API (partner-ext-api.myrealtrip.com) that lets marketing/affiliate partners search products, generate trackable MyLink short links, and pull revenue and reservation reports, secured with a Bearer API key. It also operates an official public Model Context Protocol (MCP) server that exposes real-time flight, stay, and tour/activity search to AI assistants such as Claude, Cursor, and Gemini CLI.
image: https://dffoxz5he03rp.cloudfront.net/logos/mrt_main_og_image.png
layout: provider
mcp_servers:
- description: Official MyRealTrip (마이리얼트립) MCP server. Exposes real-time flight, stay, and tour/activity search over the Model Context Protocol for AI clients (Claude Desktop/Code, Cursor, Codex CLI, Gemini CLI, Wi
  name: My Real Trip MCP Server
  slug: myrealtrip
modified: '2026-10-06'
name: My Real Trip
nav: Providers
network: true
overview: 'My Real Trip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Tourism, and Flights.


  My Real Trip''s developer surface includes documentation, getting-started guide, support, signup flow, authentication, sandbox, and 21 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 14
  name: My Real Trip Rate Limits
  slug: my-real-trip-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 27.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.25
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 44.8
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 28.2
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/my-real-trip/my-real-trip-2026-08-07T184503.png
security:
- kind: authentication
  name: My Real Trip Authentication
  slug: my-real-trip-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: My Real Trip Domain Security
  slug: my-real-trip-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Generate a MyRealTrip marketing link
  slug: my-real-trip-generate-marketing-link
  url: https://artifacts.apis.io/my-real-trip/skills/my-real-trip-generate-marketing-link.md
- name: Pull MyRealTrip partner revenue and reservations
  slug: my-real-trip-partner-reporting
  url: https://artifacts.apis.io/my-real-trip/skills/my-real-trip-partner-reporting.md
slug: my-real-trip
tags:
- Company
- Consumer
- Travel
- Tourism
- Flights
- Accommodation
- Tours and Activities
- Affiliates
- MCP
- South Korea
website: https://www.myrealtrip.com/
---
