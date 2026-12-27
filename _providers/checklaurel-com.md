---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) listed in the official MCP Registry as com.checklaurel/laurel, which lets AI assistants "find products vetted for low-tox materials, from Laurel's curated catalog."
  name: Laurel MCP Server
  slug: laurel-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/checklaurel-com/rate-limits/checklaurel-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checklaurel-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checklaurel-com/plans/checklaurel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checklaurel-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/checklaurel-com/authentication/checklaurel-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checklaurel-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/checklaurel-com/scopes/checklaurel-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/checklaurel-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/checklaurel-com/well-known/checklaurel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checklaurel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/checklaurel-com/hosts/checklaurel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checklaurel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/checklaurel-com/vendors/checklaurel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/checklaurel-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/checklaurel-com/security/checklaurel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checklaurel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://checklaurel.com/
- group: operate
  title: ''
  type: Support
  url: https://checklaurel.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checklaurel.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checklaurel.com/privacy
- group: commercial
  href: https://artifacts.apis.io/checklaurel-com/terms/checklaurel-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/checklaurel-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/checklaurel-com/privacy/checklaurel-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/checklaurel-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/checklaurel-com/eligibility/checklaurel-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/checklaurel-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/checklaurel-com/ai-preferences/checklaurel-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/checklaurel-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/checklaurel-com/data-license/checklaurel-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/checklaurel-com-data-license.yml
created: '2026-11-03'
description: Laurel (checklaurel.com, operated by Cakelore, Inc. of Los Angeles, CA) is a consumer shopping guide for finding low-tox, vetted products for the home, kitchen, wardrobe and family life, with categories spanning air and water filtration, bedding, cookware, food storage, clothing and kids' products, and a focus on helping shoppers buy less plastic. Laurel also offers connectors for AI assistants, including a remote MCP server (com.checklaurel/laurel) listed in the MCP Registry that lets assistants search its curated catalog of products vetted for low-tox materials.
image: https://checklaurel.com/favicon.ico
layout: provider
modified: '2026-11-03'
name: Laurel
nav: Providers
network: true
overview: 'Laurel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Products, E-Commerce, Product Discovery, and Low Tox.


  Laurel''s developer surface includes authentication, support, and 15 more developer resources.'
plans:
- name: Laurel Plans Pricing
  plan_count: 2
  slug: checklaurel-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Laurel Rate Limits
  slug: checklaurel-com-rate-limits
scopes:
- name: Laurel Scopes
  scope_count: 3
  slug: checklaurel-com-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 23.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/checklaurel-com/checklaurel-com-2026-12-08T195856.png
security:
- kind: authentication
  name: Laurel Authentication
  slug: checklaurel-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Laurel Domain Security
  slug: checklaurel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: checklaurel-com
tags:
- Company
- Consumer Products
- E-Commerce
- Product Discovery
- Low Tox
- Sustainability
- MCP
- Shopping
website: https://checklaurel.com/
---
