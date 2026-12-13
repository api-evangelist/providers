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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/beekeeper/llms/beekeeper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beekeeper-llms.txt
- group: agent
  href: https://artifacts.apis.io/beekeeper/well-known/beekeeper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beekeeper-well-known.yml
- group: other
  href: https://artifacts.apis.io/beekeeper/hosts/beekeeper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beekeeper-hosts.yml
- group: other
  href: https://artifacts.apis.io/beekeeper/vendors/beekeeper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beekeeper-vendors.yml
- group: build
  href: https://artifacts.apis.io/beekeeper/packages/beekeeper-packages.yml
  title: ''
  type: SDKs
  url: packages/beekeeper-packages.yml
- group: build
  href: https://artifacts.apis.io/beekeeper/packages/beekeeper-packages.yml
  title: ''
  type: Packages
  url: packages/beekeeper-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.lumapps.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.lumapps.com/platform/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.lumapps.com/insights/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lumapps.com/index.html
- group: company
  title: ''
  type: Blog
  url: https://www.lumapps.com/insights/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lumapps.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lumapps
- group: auth
  href: https://artifacts.apis.io/beekeeper/security/beekeeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beekeeper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lumapps.com/beekeeper
coverage:
  checked: '2026-09-27'
  detail: Developer portal pages are HTML shells rendered by JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.lumapps.com/index.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Beekeeper provides an employee communication platform that enables frontline teams to stay informed, collaborate, and access company resources via mobile and web apps. After being acquired by LumApps, Beekeeper continues as a product within the LumApps suite, offering features such as shift scheduling, real‑time messaging, and integration with enterprise tools. The platform serves retail, hospitality, and other frontline‑focused industries, helping organizations improve engagement and operational efficiency.
image: https://cdn.prod.website-files.com/694159454607d4764c350591/6a025ba1ef4d4ee97b17589a_en-lumapps-modern-employee-intranet.jpg
layout: provider
modified: '2026-09-27'
name: Beekeeper
nav: Providers
network: true
overview: 'Beekeeper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, Employee Engagement, Frontline, and Software-as-a-Service.


  Beekeeper''s developer surface includes support, engineering blog, documentation, and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 15.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beekeeper/beekeeper-2026-10-11T101730.png
security:
- kind: domain-security
  name: Beekeeper Domain Security
  slug: beekeeper-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: beekeeper
tags:
- Company
- Communications
- Employee Engagement
- Frontline
- Software-as-a-Service
website: https://www.lumapps.com/beekeeper
---
