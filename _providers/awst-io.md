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
- group: commercial
  href: https://artifacts.apis.io/awst-io/plans/awst-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awst-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/awst-io/hosts/awst-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awst-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/awst-io/vendors/awst-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awst-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workramen.com/terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://app.workramen.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.workramen.com/blog/unveiling-workramens-digital-signature-solution
- group: auth
  href: https://artifacts.apis.io/awst-io/security/awst-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awst-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awst.io
- group: commercial
  href: https://artifacts.apis.io/awst-io/terms/awst-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/awst-io-terms-of-service.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://awst.io
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: WorkRamen, created by the team at AWST, provides a productivity platform that combines intelligent scheduling, secure document sharing, trackable links, and instant e‑signatures. It serves small and medium‑sized businesses, startups, sales and marketing teams, professional services, educational institutions, and freelancers, enabling them to streamline workflows, accept payments, and accelerate deal closures. The service offers a 14‑day free trial with no credit card required.
image: https://cdn.prod.website-files.com/656eaeba0be1d5284a76dd49/6644b61def38e39ae5800976_UI%20Images.png
layout: provider
modified: '2026-10-25'
name: AWST
nav: Providers
network: true
overview: 'AWST is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, Scheduling, Document Sharing, E-Signature, and Payments.


  AWST''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: AWST Plans Pricing
  plan_count: 3
  slug: awst-io-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/awst-io/awst-io-2026-11-03T121429.png
security:
- kind: domain-security
  name: AWST Domain Security
  slug: awst-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: awst-io
tags:
- Productivity
- Scheduling
- Document Sharing
- E-Signature
- Payments
- SMB Tools
website: https://awst.io
---
