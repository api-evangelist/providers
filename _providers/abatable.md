---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A hosted Model Context Protocol endpoint operated by Abatable at mcp.abatable.com, fronted by Cloudflare Access. It advertises itself as an OAuth protected resource under RFC 9728 and publishes RFC 84
  name: Abatable MCP Server
  slug: abatable-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://abatable.com/
- group: company
  title: ''
  type: Blog
  url: https://abatable.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://abatable.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abatable.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abatable.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.abatable.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Abatable
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abatable/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@abatable
- group: operate
  title: ''
  type: StatusPage
  url: https://status.abatable.com/
- group: agent
  href: https://artifacts.apis.io/abatable/llms/abatable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abatable-llms.txt
- group: agent
  href: https://artifacts.apis.io/abatable/well-known/abatable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abatable-well-known.yml
- group: agent
  href: https://artifacts.apis.io/abatable/mcp/abatable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abatable-mcp.yml
- group: auth
  href: https://artifacts.apis.io/abatable/authentication/abatable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abatable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/abatable/scopes/abatable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/abatable-scopes.yml
- group: design
  href: https://artifacts.apis.io/abatable/conformance/abatable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abatable-conformance.yml
- group: design
  href: https://artifacts.apis.io/abatable/conventions/abatable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abatable-conventions.yml
- group: design
  href: https://artifacts.apis.io/abatable/lifecycle/abatable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abatable-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/abatable/plans/abatable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abatable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abatable/rate-limits/abatable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abatable-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/abatable/packages/abatable-packages.yml
  title: ''
  type: Packages
  url: packages/abatable-packages.yml
- group: auth
  href: https://artifacts.apis.io/abatable/security/abatable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abatable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/abatable/terms/abatable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abatable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abatable/privacy/abatable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abatable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abatable/eligibility/abatable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abatable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/abatable/ai-preferences/abatable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abatable-ai-preferences.yml
created: '2026-09-05'
description: Abatable (legal entity Zero Imprint Ltd, London) operates a procurement and intelligence platform for environmental assets — principally voluntary carbon credits and CORSIA-eligible units. Buyers run structured RFPs against a network of 5,000+ project developers, commission tiered third-party due diligence, and monitor delivered portfolios from one dashboard; investors and developers buy the same market intelligence layer, built from 85,000+ transaction price points, vintage forward curves, country policy profiles and supply/demand tracking across 18,000+ projects in 23 registries. The company holds no inventory and represents no seller, and is funded by buyers rather than suppliers. The product is delivered as an authenticated SaaS application at app.abatable.com; there is no public developer program, no published API reference and no machine-readable contract, though the company does operate an undocumented, OAuth-gated Model Context Protocol server at mcp.abatable.com.
image: https://cdn.prod.website-files.com/6a21901ab9e1e5d902f470f8/6a21901ab9e1e5d902f471a6_abatable-open-graph.jpg
layout: provider
mcp_servers:
- description: A hosted Model Context Protocol server operated by Abatable at mcp.abatable.com. It is not announced anywhere on abatable.com, in the site llms.txt, or in the GitHub organisation — it was found by pro
  name: Abatable MCP Server
  slug: abatable-mcp-server
modified: '2026-09-05'
name: Abatable
nav: Providers
network: true
overview: 'Abatable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon Markets, Carbon Credits, Carbon Offsets, Environmental Assets, and Voluntary Carbon Market.


  Abatable''s developer surface includes engineering blog, support, YouTube channel, authentication, and 22 more developer resources.'
plans:
- name: Abatable Plans Pricing
  plan_count: 0
  slug: abatable-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Abatable Rate Limits
  slug: abatable-rate-limits
scopes:
- name: Abatable Scopes
  scope_count: 14
  slug: abatable-scopes
  summary_line: 14 scopes · authorizationCode
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.13
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 25.1
  provenance:
    conformance: first-party
    mcp: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abatable/abatable-2026-10-11T092400.png
security:
- kind: authentication
  name: Abatable Authentication
  slug: abatable-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Abatable Domain Security
  slug: abatable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abatable
tags:
- Carbon Markets
- Carbon Credits
- Carbon Offsets
- Environmental Assets
- Voluntary Carbon Market
- CORSIA
- Climate
- Sustainability
- Net Zero
- Procurement
- Market Intelligence
- Due Diligence
- ESG
- MCP
website: https://abatable.com/
---
