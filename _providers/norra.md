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
- group: auth
  title: ''
  type: Compliance
  url: https://www.norra.io/trust
- group: agent
  href: https://artifacts.apis.io/norra/llms/norra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/norra-llms.txt
- group: other
  href: https://artifacts.apis.io/norra/hosts/norra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/norra-hosts.yml
- group: other
  href: https://artifacts.apis.io/norra/vendors/norra-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/norra-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.norra.io/blog/category/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.norra.io/blog/snf-equipment-tracking-staff-onboarding
- group: company
  title: ''
  type: Website
  url: https://www.norra.io
- group: company
  title: ''
  type: Blog
  url: https://www.norra.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.norra.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.norra.io/status
- group: start
  title: ''
  type: Login
  url: https://app.norra.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.norra.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.norra.io/privacy
- group: auth
  href: https://artifacts.apis.io/norra/security/norra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/norra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/norra/security/norra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/norra-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: Norra ships a sealed hardware+SaaS equipment-tracking product for skilled nursing facilities with a customer login at app.norra.io; the marketing site has no Developers, API, Integrations or Docs section, llms.txt indexes 226 marketing and blog pages with no developer content, docs.norra.io is a Papermark document-sharing instance whose root 302s to the marketing homepage, and the only machine-readable behavior on the customer app is an internal /api/health check.
  evidence:
  - status: 404
    url: https://www.norra.io/api
  - status: 404
    url: https://www.norra.io/developers
  - status: 404
    url: https://www.norra.io/docs
  - status: 404
    url: https://www.norra.io/openapi.json
  - status: 404
    url: https://app.norra.io/api/v1/openapi.json
  - status: 404
    url: https://app.norra.io/api/docs
  - status: 200
    url: https://docs.norra.io/
  - status: 200
    url: https://www.norra.io/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Norra is an AI-powered asset management platform purpose-built for skilled nursing facilities, pairing battery-powered smart tags on owned and rented equipment with wall-mounted room units to give SNF teams a live, room-level map of beds, wheelchairs, patient lifts, pumps, oxygen concentrators and other durable medical equipment. The platform helps single-site operators and multi-facility SNF networks cut rental overspend, prevent equipment loss, improve utilization and coordinate inventory sharing across buildings, with controls aligned to HIPAA. Norra was founded by Ben Rubin and Yining Zhang and is backed by Y Combinator.
image: https://www.norra.io/img/og-norra-equipment-manager-v3.jpg
layout: provider
modified: '2026-12-24'
name: Norra
nav: Providers
network: true
overview: 'Norra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Skilled Nursing, Asset Management, Equipment Tracking, DME, and Healthcare.


  Norra''s developer surface includes documentation, getting-started guide, engineering blog, support, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Norra Domain Security
  slug: norra-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Norra Trust Center
  slug: norra-trust-center
  summary_line: SOC 2, HIPAA
slug: norra
tags:
- Skilled Nursing
- Asset Management
- Equipment Tracking
- DME
- Healthcare
- Real-Time Location
- Multi-Facility Operations
- IoT
website: https://www.norra.io
---
