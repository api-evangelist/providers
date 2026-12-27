---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An OAuth-protected Model Context Protocol endpoint served from LiftLab's own hostname connect.liftlab.com, discovered by certificate-transparency enumeration rather than from documentation. An anonymo
  name: LiftLab Connect MCP Server
  slug: liftlab-connect-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/liftlab/security/liftlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liftlab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liftlab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://liftlab.com/resources/
- group: start
  title: ''
  type: GettingStarted
  url: https://liftlab.com/platform/unified-marketing-measurement/
- group: operate
  title: ''
  type: Support
  url: https://liftlab.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://liftlab.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://liftlab.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liftlab.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liftlab.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/liftlab/llms/liftlab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liftlab-llms.txt
- group: design
  href: https://artifacts.apis.io/liftlab/conformance/liftlab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liftlab-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://liftlab-analytics-inc.trust.site/
- group: auth
  href: https://artifacts.apis.io/liftlab/security/liftlab-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/liftlab-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/liftlab/mcp/liftlab-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/liftlab-mcp.yml
- group: auth
  href: https://artifacts.apis.io/liftlab/authentication/liftlab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liftlab-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liftlab/scopes/liftlab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liftlab-scopes.yml
- group: agent
  href: https://artifacts.apis.io/liftlab/well-known/liftlab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liftlab-well-known.yml
- group: operate
  href: https://artifacts.apis.io/liftlab/rate-limits/liftlab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liftlab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liftlab/plans/liftlab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liftlab-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/liftlab/terms/liftlab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liftlab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liftlab/privacy/liftlab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liftlab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liftlab/compliance/liftlab-compliance.yml
  title: ''
  type: Attestations
  url: compliance/liftlab-compliance.yml
- group: other
  href: https://artifacts.apis.io/liftlab/eligibility/liftlab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liftlab-eligibility.yml
created: '2026-07-17'
description: 'LiftLab (LiftLab Analytics, Inc.) is a marketing measurement and capital allocation platform for enterprise marketing, analytics, and finance leaders. Its Two-Stage Agile Marketing Mix Model (AMM) separates ad marketplace auction dynamics — CPM/CPC volatility and competitive pressure — from true consumer demand response, producing channel response curves and marginal ROI (mROAS) that are not contaminated by marketplace noise. A geo-based Incrementality Testing Suite feeds causal results back into the model through the Trust Engine as permanent calibration inputs, PlatformSense applies live ad platform data to those stable curves for daily channel intelligence, the Scenario Planner turns model output into constraint-aware, finance-ready budget plans, and Miles AI answers natural-language questions grounded in the model. LiftLab serves D2C/ecommerce, CPG, and omnichannel retail brands including Pandora, Cinemark, Quicken, SKIMS, and Thrive Market. Headquartered in Oakland, CA;
  SOC 2 Type II and ISO 27001:2013 certified, GDPR and CCPA compliant. LiftLab publishes no developer portal, no API documentation and no OpenAPI, but it does operate one undocumented machine surface: an OAuth-protected Model Context Protocol endpoint at https://connect.liftlab.com/server/api/mcp, advertised through RFC 8414 and RFC 9728 discovery documents on its own hostname and scoped for a Claude connector. That host is a white-labeled TapClicks deployment, so the agent surface is served by LiftLab but supplied by a vendor.'
image: https://liftlab.com/assets/logo.svg
layout: provider
mcp_servers:
- description: A live, OAuth-protected Model Context Protocol server served from LiftLab's own hostname connect.liftlab.com. Discovered through certificate-transparency enumeration of *.liftlab.com, not from any Lif
  name: LiftLab Connect MCP Server
  slug: liftlab-connect-mcp-server
modified: '2026-08-13'
name: LiftLab
nav: Providers
network: true
overview: 'LiftLab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Marketing, Marketing Measurement, and Marketing Mix Modeling.


  LiftLab''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, authentication, and 17 more developer resources.'
plans:
- name: LiftLab Plans Pricing
  plan_count: 0
  slug: liftlab-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: LiftLab Rate Limits
  slug: liftlab-rate-limits
scopes:
- name: LiftLab Scopes
  scope_count: 1
  slug: liftlab-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 28.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liftlab/liftlab-2026-07-25T225100.png
security:
- kind: authentication
  name: LiftLab Authentication
  slug: liftlab-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LiftLab Domain Security
  slug: liftlab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LiftLab Trust Center
  slug: liftlab-trust-center
  summary_line: SOC 2, SOC 2 Type II, ISO 27001, ISO 27001:2013, GDPR, CCPA
slug: liftlab
tags:
- Company
- Enterprise
- Marketing
- Marketing Measurement
- Marketing Mix Modeling
- Incrementality
- Analytics
- MarTech
- Attribution
- Budget Optimization
- Data Science
- Software-as-a-Service
website: https://liftlab.com/
---
