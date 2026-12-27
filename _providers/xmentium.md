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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: xMentium markets APIs and an MCP server for ISVs, data platforms and AI tooling vendors to build native integrations with its xTract document-intelligence platform ("Build native integrations using ou
  name: xMentium API
  slug: xmentium-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.xmentium.com/
- group: agent
  href: https://artifacts.apis.io/xmentium/well-known/xmentium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xmentium-well-known.yml
- group: other
  href: https://artifacts.apis.io/xmentium/hosts/xmentium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xmentium-hosts.yml
- group: other
  href: https://artifacts.apis.io/xmentium/vendors/xmentium-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xmentium-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xmentium/security/xmentium-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xmentium-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xmentium/security/xmentium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xmentium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xmentium.com/
- group: company
  title: ''
  type: About
  url: https://xmentium.com/company
- group: operate
  title: ''
  type: Support
  url: https://xmentium.com/support
- group: operate
  title: ''
  type: Contact
  url: https://xmentium.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.xmentium.com/
- group: other
  title: ''
  type: Resources
  url: https://xmentium.com/resources
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.xmentium.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xmentium.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xmentium.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://xmentium.com/careers
coverage:
  checked: '2026-12-25'
  detail: xmentium.com/partners advertises "our APIs and MCP server" and /support lists API documentation as a customer resource, but the site (19 sitemap pages) links no public API reference, docs host or contract; api.xmentium.com answers 403 and the only app surface is the customer login at app.xmentium.com.
  evidence:
  - status: 200
    url: https://xmentium.com/partners
  - status: 200
    url: https://xmentium.com/support
  - status: 200
    url: https://xmentium.com/sitemap-0.xml
  - status: 404
    url: https://xmentium.com/llms.txt
  - status: 403
    url: https://api.xmentium.com/
  - status: 200
    url: https://app.xmentium.com/
  reason: customer-only-docs
  state: gated
created: '2026-12-25'
description: xMentium provides software that extracts structured data from complex, unstructured documents for organizations. It delivers verified data such as classifications, dates, entities, and financial terms, integrating with existing repositories, applications, analytics, workflows, and AI tools. The company serves sectors including oil and gas, manufacturing, media and entertainment, and financial services.
image: https://xmentium.com/_astro/preview.CV5rIlVJ_Z2tTawp.webp
layout: provider
modified: '2026-12-25'
name: xMentium
nav: Providers
network: true
overview: 'xMentium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Document Intelligence, Data Extraction, Artificial Intelligence, and Unstructured Data.


  xMentium''s developer surface includes support and 15 more developer resources.'
plans:
- name: xMentium Plans Pricing
  plan_count: 0
  slug: xmentium-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: xMentium Rate Limits
  slug: xmentium-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 14.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: xMentium Domain Security
  slug: xmentium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: xMentium Trust Center
  slug: xmentium-trust-center
  summary_line: SOC 2
slug: xmentium
tags:
- Company
- Document Intelligence
- Data Extraction
- Artificial Intelligence
- Unstructured Data
- Enterprise Software
website: https://xmentium.com/
---
