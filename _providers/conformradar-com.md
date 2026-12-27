---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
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
    mcp_registry_listing: hosted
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
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Free remote MCP server (Streamable HTTP, no key and no account during the launch phase) that lets AI agents scan a live shop (up to 20 public pages, 16 checks), check page HTML or text before it goes '
  name: ConformRadar MCP Server
  slug: conformradar-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/conformradar-com/rate-limits/conformradar-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conformradar-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/conformradar-com/plans/conformradar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conformradar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/conformradar-com/conventions/conformradar-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conformradar-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/conformradar-com/authentication/conformradar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conformradar-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/conformradar-com/mcp/conformradar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/conformradar-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/conformradar-com/hosts/conformradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conformradar-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/conformradar-com/security/conformradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conformradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conformradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://conformradar.com/en/ai-agents
- group: docs
  title: ''
  type: Guides
  url: https://conformradar.com/en/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://conformradar.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conformradar.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conformradar.com/en/privacy
- group: company
  title: ''
  type: About
  url: https://conformradar.com/en/about
- group: commercial
  href: https://artifacts.apis.io/conformradar-com/terms/conformradar-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conformradar-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conformradar-com/privacy/conformradar-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conformradar-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conformradar-com/eligibility/conformradar-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conformradar-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conformradar-com/ai-preferences/conformradar-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conformradar-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conformradar-com/data-license/conformradar-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conformradar-com-data-license.yml
created: '2026-11-04'
description: 'ConformRadar is a private, independent e-commerce compliance checker designed in Paris. It reads an online shop''s public pages (at most 20, respecting robots.txt) and flags what is missing or risky against 2026 French and EU rules: environmental claims (Directive 2024/825 EmpCo), GPSR manufacturer information (Regulation (EU) 2023/988), legal guarantee and consumer mediator, the online withdrawal button, the EPR unique identifier/Triman, strikethrough prices, customer reviews and textile labelling, citing the legal article behind each of its sixteen checks. It also offers a free remote MCP server (https://conformradar.com/mcp, Streamable HTTP) with tools such as scan_website, get_scan_result, check_html and check_text so AI agents can check sites and texts before they go live. It is not affiliated with any public authority and its reports are not legal advice.'
image: https://conformradar.com/static/og-en.png
layout: provider
mcp_servers:
- description: Official remote MCP server published by ConformRadar for checking websites, pages and texts against French consumer and e-commerce law (and EU rules applying in France).
  name: ConformRadar MCP Server
  slug: conformradar-mcp-server
modified: '2026-11-04'
name: ConformRadar
nav: Providers
network: true
overview: 'ConformRadar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, E-Commerce, Regulatory Compliance, and GPSR.


  ConformRadar''s developer surface includes authentication, documentation, pricing, and 16 more developer resources.'
plans:
- name: ConformRadar Plans Pricing
  plan_count: 4
  slug: conformradar-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: ConformRadar Rate Limits
  slug: conformradar-com-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ConformRadar Authentication
  slug: conformradar-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ConformRadar Domain Security
  slug: conformradar-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conformradar-com
tags:
- Company
- Compliance
- E-Commerce
- Regulatory Compliance
- GPSR
- Consumer Protection
- MCP
- AI Agents
- France
- European Union
website: https://conformradar.com/
---
