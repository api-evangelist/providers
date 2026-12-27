---
access_model:
  confidence: medium
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - https://admagica.ai/pricing
  - https://admagica.ai/register
  - https://api.admagica.ai/api/payments/bundled-plans
  trial: true
  try_now: true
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
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/admagica-ai/mcp/admagica-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/admagica-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/admagica-ai/well-known/admagica-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/admagica-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/admagica-ai/hosts/admagica-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/admagica-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/admagica-ai/integrations/admagica-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/admagica-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/admagica-ai/vendors/admagica-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/admagica-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/admagica-ai/security/admagica-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/admagica-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://admagica.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://admagica.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://admagica.ai/blogs
- group: start
  title: ''
  type: SignUp
  url: https://admagica.ai/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://admagica.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://admagica.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdMagica
- group: commercial
  href: https://artifacts.apis.io/admagica-ai/plans/admagica-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/admagica-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/admagica-ai/rate-limits/admagica-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/admagica-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/admagica-ai/terms/admagica-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/admagica-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/admagica-ai/privacy/admagica-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/admagica-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/admagica-ai/eligibility/admagica-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/admagica-ai-eligibility.yml
- group: docs
  title: ''
  type: Documentation
  url: https://admagica.ai/docs
coverage:
  checked: '2026-08-12'
  detail: AdMagica AI ships an end-user marketing SaaS with no developer program at all — the sitemap lists only marketing, blog, case-study and signup routes, /docs and /redoc return the site's 200-with-404 Next.js shell, and the one live backend host (api.admagica.ai) is disallowed to crawlers in robots.txt, serves no OpenAPI at any conventional path, and answers 401 Authentication required on every non-pricing route.
  evidence:
  - status: 404
    url: https://api.admagica.ai/openapi.json
  - status: 404
    url: https://api.admagica.ai/api/docs
  - status: 200
    url: https://admagica.ai/docs
  - status: 404
    url: https://admagica.ai/llms.txt
  - status: 404
    url: https://admagica.ai/.well-known/agent-card.json
  - status: 401
    url: https://api.admagica.ai/api/credits/trial-status
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: AdMagica.ai is an AI-powered creative advertising platform founded in 2023 and headquartered in London, United Kingdom, that helps e-commerce brands, marketers, and creators generate high-performing ad creatives and manage campaigns at scale. Its "AI marketing agents" automate ad-creative generation, campaign management, and multi-channel publishing to networks such as Meta, Google, LinkedIn, and Instagram, replacing expensive agency and design workflows with template-driven, product-specific ad production. The platform is an end-user marketing SaaS; it currently publishes no public developer API, OpenAPI, or developer documentation. This profile was surfaced as a portfolio company of 500 Global and enriched from the company's public website.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/admagica-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.admagica.ai over HTTP.
  name: AdMagica AI MCP Server
  slug: admagica-ai
modified: '2026-08-12'
name: AdMagica AI
nav: Providers
network: true
overview: 'AdMagica AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing, Artificial Intelligence, and Creative.


  AdMagica AI''s developer surface includes pricing, engineering blog, signup flow, documentation, and 15 more developer resources.'
plans:
- name: AdMagica AI Plans Pricing
  plan_count: 37
  slug: admagica-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: AdMagica AI Rate Limits
  slug: admagica-ai-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 20.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.39
  coverage:
    artifact_dirs: 20
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/admagica-ai/admagica-ai-2026-07-25T181639.png
security:
- kind: domain-security
  name: AdMagica AI Domain Security
  slug: admagica-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: admagica-ai
tags:
- Company
- Advertising
- Marketing
- Artificial Intelligence
- Creative
- AdTech
- Software-as-a-Service
website: https://admagica.ai
---
