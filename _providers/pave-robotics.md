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
  href: https://artifacts.apis.io/pave-robotics/llms/pave-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pave-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/pave-robotics/hosts/pave-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pave-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/pave-robotics/vendors/pave-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pave-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pave-robotics/security/pave-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pave-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pave-robotics.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pave-Robotics
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pave-robotics.com/privacy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PaveRobotics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pave-robotics
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://pave-robotics.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Pave Robotics sells a truck-towed crack-sealing robot (Tracer-125) as a pay-by-the-mile field service; its single-page Lovable site, llms.txt and sitemap list only marketing, project-map and contact pages, with no docs, API host or contract (api.pave-robotics.com does not resolve), and its only GitHub repo is a LinuxCNC fork.
  evidence:
  - status: 200
    url: https://pave-robotics.com/
  - status: 200
    url: https://pave-robotics.com/llms.txt
  - status: 200
    url: https://pave-robotics.com/sitemap.xml
  - status: 200
    url: https://pave-robotics.com/live
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Pave Robotics builds the Tracer-125, a truck-towed, semi-autonomous robotic platform that tracks cracks in asphalt roads and applies heated rubberized sealant, letting a single operator seal cracks from the vehicle instead of walking traffic lanes. It serves state DOTs, municipalities and paving contractors on a pay-by-the-mile model with a Pave employee in the field, and is backed by Y Combinator (W25). The company publishes no public API, SDK or developer program.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/a34cd74e-f430-46b0-bb7a-8b50bd917e75/id-preview-f1ade6ec--b2fe0ff9-dd70-474d-99f1-bc92126f403a.lovable.app-1783381615264.png
layout: provider
modified: '2026-12-23'
name: Pave Robotics
nav: Providers
network: true
overview: 'Pave Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Road Maintenance, Pavement Preservation, and Infrastructure.


  Pave Robotics'' developer surface includes YouTube channel and 9 more developer resources.'
plans:
- name: Pave Robotics Plans Pricing
  plan_count: 0
  slug: pave-robotics-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Pave Robotics Rate Limits
  slug: pave-robotics-rate-limits
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 13.3
      score: 8.5
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pave Robotics Domain Security
  slug: pave-robotics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pave-robotics
tags:
- Company
- Robotics
- Road Maintenance
- Pavement Preservation
- Infrastructure
- Construction
- Government
website: https://pave-robotics.com
---
