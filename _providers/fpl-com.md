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
  band: human-only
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/fpl-com/hosts/fpl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fpl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fpl-com/vendors/fpl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fpl-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.fpl.com/help/mesp.html
- group: start
  title: ''
  type: SignUp
  url: https://www.fpl.com/northwest/business/save/programs/commercial-surge-protection/sign-up.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.fpl.com/news/energy-news.html
- group: company
  title: ''
  type: Blog
  url: https://www.fpl.com/blog/ask-the-expert.html
- group: auth
  href: https://artifacts.apis.io/fpl-com/security/fpl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fpl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fpl.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fpl.com/support/contact/using-fpl-com/view-privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fpl.com/account/bill/pay-online-terms.html
- group: start
  title: FPL Partner Portal (login-gated)
  type: Portal
  url: https://partner.fpl.com/
- group: commercial
  href: https://artifacts.apis.io/fpl-com/terms/fpl-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fpl-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fpl-com/privacy/fpl-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fpl-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fpl-com/eligibility/fpl-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fpl-com-eligibility.yml
coverage:
  checked: '2026-10-13'
  detail: No API, developer portal, OpenAPI/AsyncAPI/GraphQL/MCP surface, or Green Button (Connect My Data or Download My Data) program found. api.fpl.com does not resolve; partner.fpl.com is a login-gated partner portal with no published interface; sitemap (www.fpl.com/sitemap.xml) lists no developer, data-access, or Green Button pages.
  evidence:
  - status: 200
    url: https://www.fpl.com/sitemap.xml
  - status: 200
    url: https://partner.fpl.com/
  - status: unresolved
    url: https://api.fpl.com/
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Florida Power & Light (FPL) is the largest electric utility in Florida and a subsidiary of NextEra Energy. As of 2026-10-13 it publishes no public API, developer portal, or Green Button Connect My Data program; customer usage data is available only inside the myFPL account dashboard.
layout: provider
modified: '2026-10-13'
name: Florida Power & Light
nav: Providers
network: true
overview: 'Florida Power & Light is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Utility, Energy, Florida, and Utilities.


  Florida Power & Light''s developer surface includes support, signup flow, engineering blog, developer portal, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 15.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fpl-com/fpl-com-2026-11-03T132320.png
security:
- kind: domain-security
  name: Florida Power & Light Domain Security
  slug: fpl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fpl-com
tags:
- Company
- Electric Utility
- Energy
- Florida
- Utilities
website: https://www.fpl.com
---
