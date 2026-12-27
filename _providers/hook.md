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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/hook/security/hook-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hook-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hook/security/hook-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hook-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hook/security/hook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hook.co/
- group: other
  title: ''
  type: Products
  url: https://hook.co/products
- group: company
  title: ''
  type: About
  url: https://hook.co/about-us
- group: operate
  title: ''
  type: Support
  url: https://hook.co/contact
- group: start
  title: ''
  type: Login
  url: https://app.hook.co/login
- group: company
  title: ''
  type: Blog
  url: https://hook.co/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hook.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hook.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/hook-technology/
- group: auth
  title: ''
  type: Security
  url: https://hook.co/security
- group: auth
  title: ''
  type: Compliance
  url: https://hook.co/security
- group: commercial
  href: https://artifacts.apis.io/hook/terms/hook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hook/privacy/hook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hook/compliance/hook-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hook-compliance.yml
- group: other
  href: https://artifacts.apis.io/hook/eligibility/hook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hook-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hook/data-license/hook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hook-data-license.yml
created: '2026-07-17'
description: Hook is a London-based software company building AI agents for customer success (CS) teams. Its platform integrates product usage, revenue, support, and sales data to build a 360-degree view of each account, then uses predictive models to forecast churn, renewals, net revenue retention (NRR), and expansion up to six months ahead. Named agents such as Echo and Activator surface account insights and automate the administrative work CS teams would otherwise do by hand, helping subscription businesses reduce churn and grow expansion revenue without adding headcount. Hook is a SaaS product used by customer success and revenue teams; it is not a public developer API, so this profile enriches company identity and security posture rather than API artifacts. Surfaced as a venture-portfolio lead and added to the API Evangelist network.
image: https://hook.co/en/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hook.co over HTTP.
  name: Hook MCP Server
  slug: hook
modified: '2026-07-19'
name: Hook
nav: Providers
network: true
overview: 'Hook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Success, AI Agents, Churn Prediction, and Retention.


  Hook''s developer surface includes support, engineering blog, and 17 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 19.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hook/hook-2026-07-25T221415.png
security:
- kind: domain-security
  name: Hook Domain Security
  slug: hook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hook Vulnerability Disclosure
  slug: hook-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Hook Trust Center
  slug: hook-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, GDPR
slug: hook
tags:
- Company
- Customer Success
- AI Agents
- Churn Prediction
- Retention
- Net Revenue Retention
- Software-as-a-Service
- Artificial Intelligence
website: https://hook.co/
---
