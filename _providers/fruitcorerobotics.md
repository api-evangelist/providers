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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fruitcorerobotics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://www.fruitcore-robotics.com/contact-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fruitcore-robotics.com/datenschutz
- group: company
  title: ''
  type: Newsroom
  url: https://www.fruitcore-robotics.com/en/press
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fruitcore-robotics.com/knowledge-base/start/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fruitcore-robotics.com/
- group: other
  href: https://artifacts.apis.io/fruitcorerobotics/hosts/fruitcorerobotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fruitcorerobotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/fruitcorerobotics/vendors/fruitcorerobotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fruitcorerobotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fruitcorerobotics/security/fruitcorerobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fruitcorerobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fruitcore-robotics.com
coverage:
  checked: '2026-12-18'
  detail: the provider's developer portal is reachable but no machine‑readable API specification was found
  evidence:
  - status: 200
    url: https://developer.fruitcore-robotics.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Fruitcorerobotics develops industrial physical AI platforms for automated fruit harvesting and agricultural robotics. Their solutions enable simple, economical automation with fast setup, high quality, and strong support, targeting growers seeking efficient, scalable technology. The company presents its offerings on a German-language site highlighting AI-driven robotics for the fruit industry.
image: https://www.fruitcore-robotics.com/hubfs/HORST%20Key.webp
layout: provider
modified: '2026-12-02'
name: Fruitcorerobotics
nav: Providers
network: true
overview: 'Fruitcorerobotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Agriculture, Automation, and Harvest.


  Fruitcorerobotics'' developer surface includes support, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fruitcorerobotics/fruitcorerobotics-2026-12-08T210928.png
security:
- kind: domain-security
  name: Fruitcorerobotics Domain Security
  slug: fruitcorerobotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fruitcorerobotics
tags:
- Company
- Robotics
- Agriculture
- Automation
- Harvest
website: https://www.fruitcore-robotics.com
---
