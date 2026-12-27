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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/warrior-centric-health/well-known/warrior-centric-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/warrior-centric-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/warrior-centric-health/hosts/warrior-centric-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/warrior-centric-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/warrior-centric-health/vendors/warrior-centric-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/warrior-centric-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/warrior-centric-health/security/warrior-centric-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warrior-centric-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.warriorcentrichealth.com/
coverage:
  checked: '2026-12-25'
  detail: No developer program or API documentation was found on the provider's website.
  evidence:
  - status: 200
    url: https://www.warriorcentrichealth.com/
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Warrior Centric Health (WCH) is a commercial company focused on improving population health for veterans, active‑duty service members, National Guard, reservists, and their families. By providing a solution suite that combines data and decision science, accredited education and training, and outreach tools, WCH enables healthcare facilities to deliver optimal, scalable care, reduce readmissions, fulfill community benefit missions, and improve financial performance.
image: https://www.warriorcentrichealth.com/wp-content/uploads/2019/09/WARRIOR-logotype-2line-web.png
layout: provider
modified: '2026-12-25'
name: Warrior Centric Health
nav: Providers
network: true
overview: Warrior Centric Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Population Health, Compliance-as-a-Service, Veteran Healthcare, and Healthcare Solutions.
random_paper: 38
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Warrior Centric Health Domain Security
  slug: warrior-centric-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: warrior-centric-health
tags:
- Population Health
- Compliance-as-a-Service
- Veteran Healthcare
- Healthcare Solutions
website: https://www.warriorcentrichealth.com/
---
