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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/revenue-grid/well-known/revenue-grid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revenue-grid-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.revenuegrid.com/
- group: other
  href: https://artifacts.apis.io/revenue-grid/hosts/revenue-grid-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revenue-grid-hosts.yml
- group: other
  href: https://artifacts.apis.io/revenue-grid/vendors/revenue-grid-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/revenue-grid-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revenuegrid.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://revenuegrid.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revenuegrid.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://revenuegrid.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://revenuegrid.com/news/
- group: company
  title: ''
  type: Blog
  url: https://revenuegrid.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.revenuegrid.com/articles/aircall-setup/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.revenuegrid.com/
- group: auth
  href: https://artifacts.apis.io/revenue-grid/security/revenue-grid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/revenue-grid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/revenue-grid/security/revenue-grid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revenue-grid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revenuegrid.com/
coverage:
  checked: '2026-12-20'
  detail: Documentation is public HTML but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.revenuegrid.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Revenue Grid provides a revenue intelligence platform that captures and contextualizes relationship data across sales, marketing, and service interactions. The solution integrates with CRM systems, email, and other tools to deliver actionable insights, improve data quality, and drive revenue growth for enterprises.
image: https://revenuegrid.com/wp-content/uploads/2023/09/thumbnail-main-rebranding.png
layout: provider
modified: '2026-12-20'
name: Revenue Grid
nav: Providers
network: true
overview: 'Revenue Grid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Revenue Intelligence, Sales Automation, CRM Integration, Data Analytics, and Enterprise Software.


  Revenue Grid''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revenue Grid Domain Security
  slug: revenue-grid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Revenue Grid Trust Center
  slug: revenue-grid-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: revenue-grid
tags:
- Revenue Intelligence
- Sales Automation
- CRM Integration
- Data Analytics
- Enterprise Software
website: https://revenuegrid.com/
---
