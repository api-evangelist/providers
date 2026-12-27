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
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/inkvoice-net/llms/inkvoice-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inkvoice-net-llms.txt
- group: other
  href: https://artifacts.apis.io/inkvoice-net/a2a/inkvoice-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/inkvoice-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/inkvoice-net/well-known/inkvoice-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inkvoice-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/inkvoice-net/hosts/inkvoice-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inkvoice-net-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://inkvoice.net/login
- group: auth
  href: https://artifacts.apis.io/inkvoice-net/security/inkvoice-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkvoice-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inkvoice.net/
- group: other
  title: ''
  type: x-coverage
  url: https://inkvoice.net/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://api.inkvoice.net/mcp
  - status: 200
    url: https://inkvoice.net/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: InkVoice provides a cloud‑based invoicing platform focused on German e‑invoicing standards XRechnung and ZUGFeRD. It offers free tools, multi‑currency invoices, automatic tax handling, and compliance with EU regulations. Users can generate PDFs, XML, and ZUGFeRD PDFs, track payments, and export data, all hosted in the EU with no credit‑card required for the free tier.
image: https://inkvoice.net/og-image.png
layout: provider
modified: '2026-11-12'
name: InkVoice
nav: Providers
network: true
overview: InkVoice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing, Software-as-a-Service, EU, XRechnung, and ZUGFeRD.
random_paper: 28
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inkvoice-net/inkvoice-net-2026-12-08T220609.png
security:
- kind: domain-security
  name: InkVoice Domain Security
  slug: inkvoice-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inkvoice-net
tags:
- Invoicing
- Software-as-a-Service
- EU
- XRechnung
- ZUGFeRD
website: https://inkvoice.net/
---
