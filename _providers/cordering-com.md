---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (registry name com.cordering/whitelabel-ordering, streamable-http) for ordering food from COrdering white-label restaurants such as Plate & Fork: list vendors, browse menus, prepare '
  name: COrdering White-Label Ordering MCP Server
  slug: whitelabel-ordering-mcp
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/cordering-com/conventions/cordering-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cordering-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cordering-com/authentication/cordering-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cordering-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cordering-com/mcp/cordering-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cordering-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cordering-com/well-known/cordering-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cordering-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cordering-com/hosts/cordering-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cordering-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cordering-com/integrations/cordering-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cordering-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/cordering-com/security/cordering-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cordering-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cordering.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cordering.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cordering.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://cordering.com/contact-clients/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nistruct
- group: commercial
  href: https://artifacts.apis.io/cordering-com/terms/cordering-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cordering-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cordering-com/eligibility/cordering-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cordering-com-eligibility.yml
created: '2026-11-04'
description: 'COrdering is a food ordering and pickup platform from Niš, Serbia, built by NIStruct d.o.o. (legal branch: NISTRUCT DOO NIS (MEDIJANA) - CORDERING BRANCH 1 NIS). It lets companies, employees, office managers and industrial sites order meals from trusted restaurants and caterers with consolidated, scheduled delivery, and lets restaurants receive orders, digitize menus and collect payments through an integrated payment system, via web and iOS/Android apps. It publishes a remote MCP server (com.cordering/whitelabel-ordering) in the official MCP registry for browsing white-label restaurant menus and placing orders.'
examples:
- key_count: 3
  name: COrdering Mcp Tools List
  slug: cordering-com-mcp-tools-list
image: https://cordering.com/wp-content/uploads/2025/08/Icon-Dark-200x200-1-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at wl-mcp.cordering.com requiring OAuth; 10 tools listed.
  name: COrdering White-Label Ordering MCP Server
  slug: cordering-white-label-ordering-mcp-server
modified: '2026-11-04'
name: COrdering
nav: Providers
network: true
overview: 'COrdering is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Ordering, Restaurant, Catering, and Corporate Meals.


  COrdering''s developer surface includes authentication, support, and 12 more developer resources.'
plans:
- name: COrdering Plans Pricing
  plan_count: 0
  slug: cordering-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: COrdering Rate Limits
  slug: cordering-com-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 68.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - serbia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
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
  name: COrdering Authentication
  slug: cordering-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: COrdering Domain Security
  slug: cordering-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cordering-com
tags:
- Company
- Food Ordering
- Restaurant
- Catering
- Corporate Meals
- Food Delivery
- Mobile App
- MCP
- Serbia
website: https://cordering.com/
---
