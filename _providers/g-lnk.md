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
  href: https://artifacts.apis.io/g-lnk/well-known/g-lnk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/g-lnk-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.glnkco.com/
- group: agent
  href: https://artifacts.apis.io/g-lnk/llms/g-lnk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/g-lnk-llms.txt
- group: other
  href: https://artifacts.apis.io/g-lnk/hosts/g-lnk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/g-lnk-hosts.yml
- group: other
  href: https://artifacts.apis.io/g-lnk/vendors/g-lnk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/g-lnk-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glnkco.com/pricing
- group: auth
  href: https://artifacts.apis.io/g-lnk/security/g-lnk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/g-lnk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/g-lnk/security/g-lnk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/g-lnk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glnkco.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healthcare.glnkco.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.healthcare.glnkco.com/terms-and-conditions
coverage:
  checked: '2026-12-16'
  detail: Documentation redirects chain to a JavaScript-rendered site with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://glnkco.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: G LNK provides an AI‑powered platform delivering real‑world healthcare intelligence across sales, market analytics, and compliance solutions. Their hub connects commercial ecosystems, offering data‑driven insights, forecasting, and transparent reporting for healthcare professionals. Backed by Y‑Combinator, G LNK unifies multiple data streams to benchmark performance and support decision‑making in the global healthcare market.
layout: provider
modified: '2026-12-16'
name: G LNK
nav: Providers
network: true
overview: 'G LNK is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Data Analytics, and Compliance.


  G LNK''s developer surface includes pricing and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 12.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: G LNK Domain Security
  slug: g-lnk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: G LNK Trust Center
  slug: g-lnk-trust-center
  summary_line: SOC 2, ISO 27001
slug: g-lnk
tags:
- Company
- Healthcare
- Artificial Intelligence
- Data Analytics
- Compliance
website: https://glnkco.com/
---
