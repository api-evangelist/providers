---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 8.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation portal for AmpUp's EV Cloud charging management platform, served at doc.ampup.io (page title "AmpUp - Apis Document"). The portal redirects to an email/password login, so no referenc
  name: AmpUp EV Cloud API
  slug: ampup-ev-cloud-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ampup/plans/ampup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ampup-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ampup/conformance/ampup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ampup-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ampup/llms/ampup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ampup-llms.txt
- group: agent
  href: https://artifacts.apis.io/ampup/well-known/ampup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ampup-well-known.yml
- group: other
  href: https://artifacts.apis.io/ampup/hosts/ampup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ampup-hosts.yml
- group: build
  href: https://artifacts.apis.io/ampup/integrations/ampup-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ampup-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ampup/vendors/ampup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ampup-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ampup/security/ampup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ampup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ampup.io/
- group: company
  title: ''
  type: Blog
  url: https://www.ampup.io/resources/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.ampup.io/blog-tag/news
- group: operate
  title: ''
  type: Support
  url: https://support.ampup.io/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://community.ampup.io/login
- group: operate
  title: ''
  type: Contact
  url: https://www.ampup.io/contact
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ampup.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ampup.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ampup.io/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ampup_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ampup-charging
created: '2026-12-09'
description: AmpUp is an electric-vehicle charging software company, founded in 2018 and incubated by Y Combinator, that powers commercial, multifamily, workplace, hospitality, municipal and fleet EV charging networks. Its products include the OCPP-certified AmpUp EV Cloud charging management software, the AmpUp EV Driver App for iOS and Android, managed EV charging, and an EV charger operations and maintenance service.
image: https://cdn.prod.website-files.com/6721430edeea100e231b3df2/67852e4b91ea8ede26cef091_ampup-ev-charging-solutions.jpg
layout: provider
modified: '2026-12-09'
name: AmpUp
nav: Providers
network: true
overview: 'AmpUp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, EV Charging, Charging Management Software, and OCPP.


  AmpUp''s developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: AmpUp Plans Pricing
  plan_count: 3
  slug: ampup-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: AmpUp Rate Limits
  slug: ampup-rate-limits
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 13.2
      score: 23.4
      weight: 0.15
    base: 23.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AmpUp Domain Security
  slug: ampup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ampup
tags:
- Company
- Electric Vehicles
- EV Charging
- Charging Management Software
- OCPP
- Fleet Management
- Energy
- Mobility
website: https://www.ampup.io/
---
