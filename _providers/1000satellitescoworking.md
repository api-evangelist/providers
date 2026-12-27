---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A remote Model Context Protocol server served from the 1000satellites.de WordPress estate under the "mcp" REST namespace. Two MCP routes are advertised in the route index — mcp-oauth-server and mcp-ad
  name: 1000 Satellites MCP Server (WordPress MCP Adapter)
  slug: mcp
- description: 'The public WordPress REST API (wp-json) of the 1000 Satellites website at 1000satellites.de: the route index of the site''s content management system, catalogued as one site surface rather than as sepa'
  name: 1000 Satellites Website (WordPress REST)
  slug: 1000satellites-de-website-wordpress-rest
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://1000satellites.de/
- group: company
  title: ''
  type: Blog
  url: https://1000satellites.de/en/news/
- group: operate
  title: ''
  type: Support
  url: https://1000satellites.de/kontakt/
- group: operate
  title: ''
  type: FAQ
  url: https://1000satellites.de/faq/
- group: commercial
  title: ''
  type: Pricing
  url: https://1000satellites.de/preise
- group: start
  title: ''
  type: SignUp
  url: https://1000satellites.de/buchung/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1000satellites.de/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1000satellites.de/datenschutz/
- group: other
  title: ''
  type: Imprint
  url: https://1000satellites.de/impressum/
- group: company
  title: ''
  type: Careers
  url: https://1000satellites.de/jobs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/1000-satellites-coworking
- group: agent
  href: https://artifacts.apis.io/1000satellitescoworking/well-known/1000satellitescoworking-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1000satellitescoworking-well-known.yml
- group: agent
  href: https://artifacts.apis.io/1000satellitescoworking/mcp/1000satellitescoworking-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1000satellitescoworking-mcp.yml
- group: build
  href: https://artifacts.apis.io/1000satellitescoworking/mcp/1000satellitescoworking-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/1000satellitescoworking-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/1000satellitescoworking/authentication/1000satellitescoworking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1000satellitescoworking-authentication.yml
- group: auth
  href: https://artifacts.apis.io/1000satellitescoworking/scopes/1000satellitescoworking-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/1000satellitescoworking-scopes.yml
- group: auth
  href: https://artifacts.apis.io/1000satellitescoworking/security/1000satellitescoworking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1000satellitescoworking-domain-security.yml
- group: design
  href: https://artifacts.apis.io/1000satellitescoworking/conformance/1000satellitescoworking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1000satellitescoworking-conformance.yml
- group: design
  href: https://artifacts.apis.io/1000satellitescoworking/errors/1000satellitescoworking-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1000satellitescoworking-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1000satellitescoworking/conventions/1000satellitescoworking-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1000satellitescoworking-conventions.yml
- group: design
  href: https://artifacts.apis.io/1000satellitescoworking/lifecycle/1000satellitescoworking-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1000satellitescoworking-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/1000satellitescoworking/data-model/1000satellitescoworking-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1000satellitescoworking-data-model.yml
- group: agent
  href: https://artifacts.apis.io/1000satellitescoworking/llms/1000satellitescoworking-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1000satellitescoworking-llms.txt
- group: build
  href: https://artifacts.apis.io/1000satellitescoworking/packages/1000satellitescoworking-packages.yml
  title: ''
  type: Packages
  url: packages/1000satellitescoworking-packages.yml
- group: commercial
  href: https://artifacts.apis.io/1000satellitescoworking/plans/1000satellitescoworking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1000satellitescoworking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/1000satellitescoworking/rate-limits/1000satellitescoworking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1000satellitescoworking-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/1000satellitescoworking/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/1000satellitescoworking/terms/1000satellitescoworking-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1000satellitescoworking-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1000satellitescoworking/privacy/1000satellitescoworking-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1000satellitescoworking-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1000satellitescoworking/eligibility/1000satellitescoworking-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1000satellitescoworking-eligibility.yml
created: '2026-09-05'
description: '1000 Satellites GmbH is a German flex-office and coworking operator founded in 2019 in Mannheim by Caro Windlin, Markus Hummelsberger and Gregory von Abendroth as a spin-off of BASF''s innovation unit Chemovator. It converts underused office space from corporate real-estate portfolios into professionally operated, decentralised "satellite" workspaces across the Rhein-Neckar region, Munich, Hamburg and Berlin, selling day passes, monthly memberships, team tickets, fixed desks, meeting rooms and event space rather than a software product. It is not a software vendor and publishes no product or developer API. Its machine-readable surface is what the company''s WordPress estate exposes on 1000satellites.de: an anonymously readable WordPress REST content API (wp/v2) serving news posts, location and marketing pages, media and site search; and — notably for a business of this kind — a live remote Model Context Protocol server published through the WordPress MCP Adapter, advertised
  by real RFC 8414 OAuth authorization-server metadata and RFC 9728 protected-resource metadata, with tools/list authentication-gated.'
image: https://1000satellites.de/wp-content/uploads/2023/12/cropped-1000-Satellites-Coworking.jpg
layout: provider
mcp_servers:
- description: 1000 Satellites publishes a live remote Model Context Protocol server on its primary marketing host. It appears in no MCP registry and in no company documentation — it was found by probing the named /
  name: 1000 Satellites MCP Server
  slug: 1000satellites
modified: '2026-09-05'
name: 1000 Satellites
nav: Providers
network: true
overview: '1000 Satellites publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Co-Working, Flex Office, Real Estate, and Office Space.


  1000 Satellites'' developer surface includes engineering blog, support, FAQ, pricing, signup flow, authentication, and 24 more developer resources.'
plans:
- name: 1000 Satellites Plans Pricing
  plan_count: 10
  slug: 1000satellitescoworking-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: 1000 Satellites Rate Limits
  slug: 1000satellitescoworking-rate-limits
scopes:
- name: 1000 Satellites Scopes
  scope_count: 1
  slug: 1000satellitescoworking-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 28.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.68
  coverage:
    artifact_dirs: 25
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 30.7
  provenance:
    conformance: first-party
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/1000satellitescoworking/1000satellitescoworking-2026-10-11T092004.png
security:
- kind: authentication
  name: 1000 Satellites Authentication
  slug: 1000satellitescoworking-authentication
  summary_line: none/oauth2 · 3 schemes
- kind: domain-security
  name: 1000 Satellites Domain Security
  slug: 1000satellitescoworking-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Answer questions about 1000 Satellites locations and services
  slug: 1000satellitescoworking-find-locations-and-services
  url: https://artifacts.apis.io/1000satellitescoworking/skills/1000satellitescoworking-find-locations-and-services.md
- name: Read the 1000 Satellites news feed
  slug: 1000satellitescoworking-read-news
  url: https://artifacts.apis.io/1000satellitescoworking/skills/1000satellitescoworking-read-news.md
slug: 1000satellitescoworking
tags:
- Company
- Co-Working
- Flex Office
- Real Estate
- Office Space
- Workplace
- Meeting Rooms
- Germany
- Content
- MCP
website: https://1000satellites.de/
---
