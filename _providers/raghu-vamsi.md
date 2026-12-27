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
- group: other
  href: https://artifacts.apis.io/raghu-vamsi/hosts/raghu-vamsi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/raghu-vamsi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/raghu-vamsi/security/raghu-vamsi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raghu-vamsi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raghuvamsi.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/raghu-vamsi-group/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Raghu_Vamsi_Group
coverage:
  checked: '2026-12-23'
  detail: Raghu Vamsi Aerospace Group is a Hyderabad precision-machining and aerospace component manufacturer; its JavaScript-rendered site (home, about, capabilities) describes machining, fabrication, gears, fasteners and assembly with no developer, docs or API section, and raghuvamsi.com returns the same SPA shell for /openapi.json and /llms.txt while api.raghuvamsi.com does not resolve.
  evidence:
  - status: 200
    url: https://raghuvamsi.com/
  - status: 200
    url: https://raghuvamsi.com/about
  - status: 200
    url: https://raghuvamsi.com/openapi.json
  - status: 0
    url: https://api.raghuvamsi.com/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Raghu Vamsi Aerospace Group is a Hyderabad, India based precision engineering and manufacturing group (founded in 1992 by G. Thrimurthulu; Raghu Vamsi Machine Tools incorporated in 2004) that machines, fabricates, treats and assembles critical structural, propulsion and mission-system components for global aerospace OEMs, with additional work in the oil & gas and power sectors and export channels to the USA and UK. It is AS9100D certified and backed by Norwest Venture Partners. It is a hardware manufacturer and publishes no public API or developer program.
layout: provider
modified: '2026-12-23'
name: Raghu Vamsi Aerospace Group
nav: Providers
network: true
overview: 'Raghu Vamsi Aerospace Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Manufacturing, Precision Engineering, and India.


  Raghu Vamsi Aerospace Group''s developer surface includes YouTube channel and 4 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raghu Vamsi Aerospace Group Domain Security
  slug: raghu-vamsi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: raghu-vamsi
tags:
- Company
- Aerospace
- Manufacturing
- Precision Engineering
- India
- Defense
website: https://raghuvamsi.com
---
