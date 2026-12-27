---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://lyreleads.com
  baseurl_source: declared
  description: Google Maps lead generation API providing search and enrichment of business leads.
  name: Lyre Leads API
  slug: lyre-leads-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/lyreleads-com/plans/lyreleads-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lyreleads-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lyreleads-com/conformance/lyreleads-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lyreleads-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lyreleads-com/llms/lyreleads-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyreleads-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lyreleads-com/well-known/lyreleads-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lyreleads-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lyreleads-com/hosts/lyreleads-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lyreleads-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lyreleads-com/vendors/lyreleads-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lyreleads-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://lyreleads.com/login
- group: auth
  href: https://artifacts.apis.io/lyreleads-com/authentication/lyreleads-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lyreleads-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lyreleads-com/security/lyreleads-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyreleads-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lyreleads.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lyreleads.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://lyreleads.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lyreleads.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lyreleads.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://lyreleads.com/blog
created: '2026-11-17'
description: Lyre Leads provides comprehensive business lead data sourced from Google Maps. Users can search for any type of business across the United States, receive detailed information including contacts, technologies, and verification status, and export results in CSV, Excel, or JSON. The platform offers a free tier with 500 leads per month and various pricing plans for higher volume, emphasizing data enrichment and automated lead generation for sales and marketing teams.
image: https://lyreleads.com/Images/og-image.png?v=5
layout: provider
modified: '2026-11-17'
name: Lyre Leads
nav: Providers
network: true
overview: 'Lyre Leads is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Lead Generation, Data Enrichment, and Marketing.


  Lyre Leads'' developer surface includes authentication, documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Lyre Leads Plans Pricing
  plan_count: 2
  slug: lyreleads-com-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 32.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.8
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 4.5
    contract_quality: 39.3
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lyreleads-com/lyreleads-com-2026-12-08T225630.png
security:
- kind: authentication
  name: Lyre Leads Authentication
  slug: lyreleads-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lyre Leads Domain Security
  slug: lyreleads-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lyreleads-com
tags:
- Business
- Lead Generation
- Data Enrichment
- Marketing
website: https://lyreleads.com/
---
