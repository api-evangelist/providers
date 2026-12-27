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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/engageli/conformance/engageli-conformance.yml
  title: ''
  type: Conformance
  url: conformance/engageli-conformance.yml
- group: agent
  href: https://artifacts.apis.io/engageli/llms/engageli-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/engageli-llms.txt
- group: agent
  href: https://artifacts.apis.io/engageli/well-known/engageli-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/engageli-well-known.yml
- group: other
  href: https://artifacts.apis.io/engageli/hosts/engageli-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engageli-hosts.yml
- group: other
  href: https://artifacts.apis.io/engageli/vendors/engageli-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engageli-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.engageli.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.engageli.com/
- group: auth
  title: ''
  type: Security
  url: https://www.engageli.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.engageli.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.engageli.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.engageli.com/blog
- group: auth
  href: https://artifacts.apis.io/engageli/security/engageli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engageli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.engageli.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.engageli.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.engageli.com/terms
coverage:
  checked: '2026-12-01'
  detail: Engageli's public website provides product information but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.engageli.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Engageli provides a virtual classroom platform that enables interactive online learning experiences. It offers features such as group‑based learning, AI‑enhanced classroom tools, engagement analytics, and game‑based learning to support K‑12, higher‑education, and corporate training. The platform focuses on active participation, real‑time collaboration, and data‑driven insights to improve educational outcomes.
image: https://www.engageli.com/hubfs/engageli_dark_logomark_transparent-1-1.png
layout: provider
modified: '2026-12-01'
name: Engageli
nav: Providers
network: true
overview: 'Engageli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Virtual Classroom, E-Learning, Collaboration, and Analytics.


  Engageli''s developer surface includes support, getting-started guide, engineering blog, and 12 more developer resources.'
plans:
- name: Engageli Plans Pricing
  plan_count: 0
  slug: engageli-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 18.4
      score: 28.7
      weight: 0.15
    base: 18.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 19.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Engageli Domain Security
  slug: engageli-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: engageli
tags:
- Education
- Virtual Classroom
- E-Learning
- Collaboration
- Analytics
website: https://www.engageli.com/
---
