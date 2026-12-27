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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/roundabout-technologies/llms/roundabout-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roundabout-technologies-llms.txt
- group: other
  href: https://artifacts.apis.io/roundabout-technologies/hosts/roundabout-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/roundabout-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/roundabout-technologies/vendors/roundabout-technologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/roundabout-technologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/roundabout-technologies/security/roundabout-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roundabout-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.roundabout.tech/
- group: company
  title: ''
  type: Blog
  url: https://www.roundabout.tech/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.roundabout.tech/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roundabout.tech/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roundabout.tech/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roundabout-tech/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.roundabout.tech/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.roundabout.tech/privacy
coverage:
  checked: '2026-12-23'
  detail: Roundabout sells camera-based AI traffic-signal control to municipalities through demo calls only; its site and llms.txt list no API, docs or SDK (www.roundabout.tech/docs is the marketing SPA shell), api.roundabout.tech does not resolve, the GitHub org roundabout-tech has no public repos, and app.roundabout.tech is a login-only customer Traffic Dashboard.
  evidence:
  - status: 200
    url: https://www.roundabout.tech/llms.txt
  - status: 200
    url: https://www.roundabout.tech/docs
  - status: 200
    url: https://app.roundabout.tech/
  - status: 200
    url: https://api.github.com/orgs/roundabout-tech
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Roundabout Technologies, Inc. is a San Francisco company (backed by Y Combinator) that builds AI-powered traffic signal control. Its perception system uses a city's existing traffic cameras to track every car, bus, bike and pedestrian at an intersection, and a reinforcement-learning agent picks the signal change that reduces wait times the most within the city's timing plans, with safety features such as dilemma-zone protection and pedestrian and cyclist phase extensions. Customers get a live Traffic Dashboard of counts, wait times and safety metrics. The company also publishes mutcd.fyi, a free searchable copy of the Manual on Uniform Traffic Control Devices. It publishes no public API or developer documentation.
image: https://www.roundabout.tech/favicon.ico
layout: provider
modified: '2026-12-23'
name: Roundabout Technologies
nav: Providers
network: true
overview: 'Roundabout Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Traffic Signals, Transportation, and Safety.


  Roundabout Technologies'' developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Roundabout Technologies Plans Pricing
  plan_count: 0
  slug: roundabout-technologies-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Roundabout Technologies Rate Limits
  slug: roundabout-technologies-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Roundabout Technologies Domain Security
  slug: roundabout-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roundabout-technologies
tags:
- Traffic Signals
- Transportation
- Safety
website: https://www.roundabout.tech/
---
