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
  url: https://trust.prometheusgroup.com/
- group: agent
  href: https://artifacts.apis.io/prometheusgroup/well-known/prometheusgroup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prometheusgroup-well-known.yml
- group: other
  href: https://artifacts.apis.io/prometheusgroup/hosts/prometheusgroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prometheusgroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/prometheusgroup/vendors/prometheusgroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prometheusgroup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prometheusgroup.com/company/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prometheusgroup.com/company/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prometheusgroup.com/pricing
- group: auth
  href: https://artifacts.apis.io/prometheusgroup/security/prometheusgroup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prometheusgroup-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prometheusgroup/security/prometheusgroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prometheusgroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prometheusgroup.com
coverage:
  checked: '2026-12-14'
  detail: No public developer program or machine‑readable API specification was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.prometheusgroup.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Prometheus Group provides enterprise asset management (EAM) software solutions for plants and facilities, helping simplify and enhance maintenance and operations tasks across SAP, Oracle, and IBM Maximo platforms. The company focuses on delivering robust, scalable tools for industries such as manufacturing, energy, healthcare, and government, aiming to improve asset reliability, reduce downtime, and optimize operational efficiency.
image: https://www.prometheusgroup.com/hubfs/PG%20Logo_White%20Background%20(1).png
layout: provider
modified: '2026-12-14'
name: Prometheus Group
nav: Providers
network: true
overview: 'Prometheus Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise Asset Management, Software, SAP, Oracle, and IBM Maximo.


  Prometheus Group''s developer surface includes pricing and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prometheus Group Domain Security
  slug: prometheusgroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Prometheus Group Trust Center
  slug: prometheusgroup-trust-center
  summary_line: SOC 2
slug: prometheusgroup
tags:
- Enterprise Asset Management
- Software
- SAP
- Oracle
- IBM Maximo
website: https://prometheusgroup.com
---
