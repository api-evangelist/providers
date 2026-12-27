---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mailstream-app/plans/mailstream-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailstream-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mailstream-app/well-known/mailstream-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailstream-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailstream-app/hosts/mailstream-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailstream-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailstream-app/vendors/mailstream-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailstream-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://mailstream.app/solutions/security
- group: commercial
  title: ''
  type: Pricing
  url: https://mailstream.app/pricing
- group: auth
  href: https://artifacts.apis.io/mailstream-app/security/mailstream-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailstream-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailstream.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mailstream.app/developers/api
- group: docs
  title: ''
  type: Documentation
  url: https://mailstream.app/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://mailstream.app/developers/api
- group: company
  title: ''
  type: Blog
  url: https://mailstream.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailstream.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailstream.app/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://dev.mailstream.app/mcp
  - status: 401
    url: https://docs.mailstream.app/mcp
  - status: 401
    url: https://my.mailstream.app/mcp
  - status: 200
    url: https://mailstream.app/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Mailstream provides a developer‑first API platform for sending physical mail, targeting AI agents and applications. Founded by Jeff Kingsford, the company leverages decades of print industry experience to offer address verification, design tools, and real‑time tracking via USPS Intelligent Mail barcodes. It aims to fill the gap in programmatic physical mail infrastructure, delivering printed pieces within 1‑2 business days and supporting webhook events for status updates.
image: https://mailstream.app/opengraph-image
layout: provider
modified: '2026-11-17'
name: Mailstream
nav: Providers
network: true
overview: 'Mailstream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mailstream, Physical Mail, AI Agents, and Developer Platform.


  Mailstream''s developer surface includes pricing, documentation, API reference, engineering blog, and 10 more developer resources.'
plans:
- name: Mailstream Plans Pricing
  plan_count: 2
  slug: mailstream-app-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 19.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.04
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.7
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 20.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailstream-app/mailstream-app-2026-12-08T225826.png
security:
- kind: domain-security
  name: Mailstream Domain Security
  slug: mailstream-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mailstream-app
tags:
- Mailstream
- Physical Mail
- AI Agents
- Developer Platform
website: https://mailstream.app/
---
