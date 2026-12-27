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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/elemeno-health/llms/elemeno-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elemeno-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/elemeno-health/well-known/elemeno-health-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elemeno-health-help-security.txt
- group: agent
  href: https://artifacts.apis.io/elemeno-health/well-known/elemeno-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elemeno-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/elemeno-health/hosts/elemeno-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elemeno-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/elemeno-health/vendors/elemeno-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elemeno-health-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.elemenohealth.com/en/
- group: company
  title: ''
  type: Newsroom
  url: https://www.elemenohealth.com/news
- group: start
  title: ''
  type: Login
  url: https://www.elemenohealth.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.elemenohealth.com/en/collections/646939-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.elemenohealth.com/
- group: auth
  href: https://artifacts.apis.io/elemeno-health/security/elemeno-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elemeno-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elemenohealth.com/
coverage:
  checked: '2026-12-01'
  detail: The provider's documentation pages are public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract is published.
  evidence:
  - status: 200
    url: https://help.elemenohealth.com/en/collections/646939-getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Elemeno Health provides an operational enablement platform that transforms institutional knowledge into frontline know‑how for health systems, rural health providers, pharmaceutical companies, and clinical trial teams. By delivering bite‑sized multimedia job aids, visual guides, and tailored training content, Elemeno helps staff access critical information at the point of care, improving compliance, reducing errors, and lowering training costs. The solution supports clinicians, nurses, and ancillary staff with on‑demand resources to ensure high‑quality patient care and operational efficiency.
image: https://static.wixstatic.com/media/25c8fc_2b201f456f0c4beeafb1be95557c87b5~mv2.png/v1/fill/w_659,h_491,al_c/25c8fc_2b201f456f0c4beeafb1be95557c87b5~mv2.png
layout: provider
modified: '2026-11-30'
name: Elemeno Health
nav: Providers
network: true
overview: 'Elemeno Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Systems, Rural Health, Pharma, Clinical Trials, and Operational Enablement.


  Elemeno Health''s developer surface includes support, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elemeno Health Domain Security
  slug: elemeno-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elemeno-health
tags:
- Health Systems
- Rural Health
- Pharma
- Clinical Trials
- Operational Enablement
- Training
website: https://www.elemenohealth.com/
---
