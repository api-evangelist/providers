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
- group: design
  href: https://artifacts.apis.io/epaymanager/conformance/epaymanager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epaymanager-conformance.yml
- group: other
  href: https://artifacts.apis.io/epaymanager/hosts/epaymanager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epaymanager-hosts.yml
- group: other
  href: https://artifacts.apis.io/epaymanager/vendors/epaymanager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epaymanager-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.epaymanager.com/press
- group: start
  title: ''
  type: Login
  url: https://www.epaymanager.com/cgi-bin/login
- group: company
  title: ''
  type: Blog
  url: https://www.epaymanager.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.epaymanager.com/partners/highway
- group: auth
  href: https://artifacts.apis.io/epaymanager/security/epaymanager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epaymanager-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epaymanager.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.epaymanager.com/developer-resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.epaymanager.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epaymanager.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epaymanager.com/privacy-policy
coverage:
  checked: '2026-11-15'
  detail: Developer resources page lists no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://dev.epaymanager.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: EpayManager provides back‑office automation for freight brokers, carriers, and factors, offering payment processing, document auditing, and working‑capital solutions through its OTR365 platform. Trusted by over 200,000 industry participants, the service streamlines payments, audits, and cash‑flow management, delivering faster, transparent financial operations for the freight logistics sector.
image: https://cdn.prod.website-files.com/699c44d450625e546cc2f579/6acd91a29fa641e6e979a592_Epay%20Social%20Preview.png
layout: provider
modified: '2026-11-15'
name: EpayManager
nav: Providers
network: true
overview: 'EpayManager is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Logistics, Payments, Automation, and Freight.


  EpayManager''s developer surface includes engineering blog, getting-started guide, documentation, pricing, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 19.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EpayManager Domain Security
  slug: epaymanager-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: epaymanager
tags:
- Finance
- Logistics
- Payments
- Automation
- Freight
website: https://epaymanager.com/
---
