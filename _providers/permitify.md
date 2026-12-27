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
api_count: 0
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.permitify.com/
- group: other
  href: https://artifacts.apis.io/permitify/hosts/permitify-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/permitify-hosts.yml
- group: other
  href: https://artifacts.apis.io/permitify/vendors/permitify-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/permitify-vendors.yml
- group: auth
  href: https://artifacts.apis.io/permitify/security/permitify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/permitify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.permitify.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.permitify.com/privacy
- group: commercial
  title: SMS Terms
  type: TermsOfService
  url: https://www.permitify.com/sms-terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.permitify.com/privacy
coverage:
  checked: '2026-12-23'
  detail: www.permitify.com is a one-page product site for a property-management texting assistant with no developer, API or docs links; dev.permitify.com redirects to a Vercel login (deployment protection) and app.permitify.com is a customer app shell.
  evidence:
  - status: 200
    url: https://www.permitify.com/
  - status: 200
    url: https://dev.permitify.com/
  - status: 401
    url: https://dev.permitify.com/mcp
  - status: 404
    url: https://www.permitify.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Permitify, Inc. builds software for the people who manage property. Its Resident Texting Assistant lets residents text a property management office's existing business number and get answers to everyday questions (trash pickup, utility setup, maintenance requests, lease and handbook questions) drawn from the property manager's own documents, handing anything it cannot answer to a person on the team. It also lists Pangea, bot-free meeting recording and notes, and Plan Review, pre-submittal review of development plans against municipal requirements. Backed by Y Combinator. Permitify publishes no public API or developer documentation.
layout: provider
modified: '2026-12-23'
name: Permitify
nav: Providers
network: true
overview: 'Permitify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Management, Real Estate, SMS, and Texting Assistant.


  Permitify''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Permitify Plans Pricing
  plan_count: 0
  slug: permitify-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Permitify Rate Limits
  slug: permitify-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.4
      score: 12.4
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Permitify Domain Security
  slug: permitify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: permitify
tags:
- Company
- Property Management
- Real Estate
- SMS
- Texting Assistant
- Permitting
- Y Combinator
website: https://www.permitify.com/
---
