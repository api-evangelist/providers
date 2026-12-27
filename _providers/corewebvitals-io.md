---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 30.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free, no-auth remote MCP server (registry io.github.corewebvitals/state-of-cwv) serving cross-site Core Web Vitals and technique metrics from real Chrome field data by CMS, CDN and framework. A live a
  name: State of Web Vitals MCP
  slug: state-of-cwv-mcp
- description: JSON-RPC 2.0 API for CoreDash real user monitoring data, sent as POST to https://app.coredash.app/api/mcp (the same endpoint as the CoreDash MCP server, registry io.github.corewebvitals/coredash). Req
  name: CoreDash API
  slug: coredash-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/corewebvitals-io/rate-limits/corewebvitals-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corewebvitals-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corewebvitals-io/plans/corewebvitals-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corewebvitals-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corewebvitals-io/conventions/corewebvitals-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corewebvitals-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corewebvitals-io/authentication/corewebvitals-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corewebvitals-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/corewebvitals-io/lifecycle/corewebvitals-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corewebvitals-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corewebvitals-io/errors/corewebvitals-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corewebvitals-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/corewebvitals-io/errors/corewebvitals-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corewebvitals-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corewebvitals-io/conformance/corewebvitals-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corewebvitals-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corewebvitals-io/well-known/corewebvitals-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corewebvitals-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/corewebvitals-io/hosts/corewebvitals-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corewebvitals-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/corewebvitals-io/integrations/corewebvitals-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corewebvitals-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corewebvitals-io/vendors/corewebvitals-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corewebvitals-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/corewebvitals-io/packages/corewebvitals-io-packages.yml
  title: ''
  type: SDKs
  url: packages/corewebvitals-io-packages.yml
- group: build
  href: https://artifacts.apis.io/corewebvitals-io/packages/corewebvitals-io-packages.yml
  title: ''
  type: Packages
  url: packages/corewebvitals-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/corewebvitals-io/security/corewebvitals-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corewebvitals-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corewebvitals.io/
- group: company
  title: ''
  type: About
  url: https://www.corewebvitals.io/about
- group: company
  title: ''
  type: Blog
  url: https://www.corewebvitals.io/pagespeed
- group: operate
  title: ''
  type: Support
  url: https://www.corewebvitals.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corewebvitals
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corewebvitals.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corewebvitals.io/privacy
- group: commercial
  href: https://artifacts.apis.io/corewebvitals-io/terms/corewebvitals-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corewebvitals-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corewebvitals-io/privacy/corewebvitals-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corewebvitals-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corewebvitals-io/eligibility/corewebvitals-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corewebvitals-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/corewebvitals-io/data-license/corewebvitals-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corewebvitals-io-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/corewebvitals/seo-superpowers
created: '2026-11-04'
description: CoreWebVitals.io is the Core Web Vitals and PageSpeed consultancy of Arjen Karel, based in Bergen op Zoom, Netherlands (KvK 27307732). Since 2009 it has worked on 300+ sites, including Adevinta, eBay and Zalando, offering audits, consultancy, Core Web Vitals fixes and free tools (critical CSS generator, PageSpeed header analyzer, speculation rules generator). It publishes the monthly State of Web Vitals report with CWV metrics by CMS, CDN and framework, exposed through a free, no-auth remote MCP server, and is behind the CoreDash real user monitoring product, which also answers through MCP.
image: https://www.corewebvitals.io/static/img/s/corewebvitals-home-hero.jpg
json_schemas:
- name: Corewebvitals Io State Of Cwv Mcp Tools List
  property_count: 0
  slug: corewebvitals-io-state-of-cwv-mcp-tools-list
layout: provider
mcp_servers:
- description: ''
  name: CoreWebVitals.io MCP Server
  slug: mcp
- description: ''
  name: CoreWebVitals.io MCP Server
  slug: mcp-2
modified: '2026-11-04'
name: CoreWebVitals.io
nav: Providers
network: true
overview: 'CoreWebVitals.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Core Web Vitals, Web Performance, Page Speed, and Real User Monitoring.


  CoreWebVitals.io''s developer surface includes authentication, engineering blog, support, and 24 more developer resources.'
plans:
- name: CoreWebVitals.io Plans Pricing
  plan_count: 4
  slug: corewebvitals-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: CoreWebVitals.io Rate Limits
  slug: corewebvitals-io-rate-limits
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 34.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.33
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.4
    catalog_earned_first_party: 24.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 41.2
    discoverability: 68.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    conformance: first-party
    mcp: first-party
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
security:
- kind: authentication
  name: CoreWebVitals.io Authentication
  slug: corewebvitals-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: CoreWebVitals.io Domain Security
  slug: corewebvitals-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corewebvitals-io
tags:
- Company
- Core Web Vitals
- Web Performance
- Page Speed
- Real User Monitoring
- Consulting
- MCP
website: https://www.corewebvitals.io/
---
