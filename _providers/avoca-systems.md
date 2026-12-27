---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.avocasystems.com/
- group: auth
  href: https://artifacts.apis.io/avoca-systems/security/avoca-systems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/avoca-systems-trust-center.yml
- group: other
  href: https://artifacts.apis.io/avoca-systems/hosts/avoca-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avoca-systems-hosts.yml
- group: build
  href: https://artifacts.apis.io/avoca-systems/integrations/avoca-systems-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/avoca-systems-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/avoca-systems/vendors/avoca-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avoca-systems-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.avocasystems.com/
- group: auth
  href: https://artifacts.apis.io/avoca-systems/security/avoca-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avoca-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avocasystems.com/
- group: operate
  title: ''
  type: Support
  url: https://www.avocasystems.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avocasystems.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avocasystems.com/terms-of-use
- group: build
  title: ''
  type: Integrations
  url: https://www.avocasystems.com/integrations
- group: company
  title: ''
  type: Newsroom
  url: https://www.avocasystems.com/news/y-combinator-s26
coverage:
  checked: '2026-12-09'
  detail: Avoca Systems sells its radiology booking and patient-experience platform through demos only; its site and sitemap carry no docs, API reference, llms.txt or pricing page, and the only machine-facing surface is a gated Trust Vault at trust.avocasystems.com.
  evidence:
  - status: 200
    url: https://www.avocasystems.com/sitemap.xml
  - status: 404
    url: https://www.avocasystems.com/docs
  - status: 404
    url: https://www.avocasystems.com/llms.txt
  - status: 404
    url: https://www.avocasystems.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Avoca Systems offers an operational intelligence platform for radiology networks that includes a booking engine, patient communications, digital intake forms, and skills‑based scheduling. The platform integrates directly with radiology information systems (RIS) and electronic health record (EHR) systems such as Karisma, Visage, Aura, Epic and Best Practice. It is designed for radiology clinics and multi‑site networks to capture referrals, automate patient journeys, and scale operations without adding headcount.
layout: provider
modified: '2026-12-09'
name: Avoca Systems
nav: Providers
network: true
overview: 'Avoca Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Radiology, Scheduling, Booking Engine, Patient Communications, and Operational Intelligence.


  Avoca Systems'' developer surface includes support and 12 more developer resources.'
plans:
- name: Avoca Systems Plans Pricing
  plan_count: 0
  slug: avoca-systems-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Avoca Systems Rate Limits
  slug: avoca-systems-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Avoca Systems Domain Security
  slug: avoca-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Avoca Systems Trust Center
  slug: avoca-systems-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, HIPAA
slug: avoca-systems
tags:
- Radiology
- Scheduling
- Booking Engine
- Patient Communications
- Operational Intelligence
- RIS integration
website: https://www.avocasystems.com/
---
