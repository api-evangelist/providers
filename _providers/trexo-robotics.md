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
- group: other
  href: https://artifacts.apis.io/trexo-robotics/hosts/trexo-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trexo-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/trexo-robotics/vendors/trexo-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trexo-robotics-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.trexorobotics.com/
- group: auth
  href: https://artifacts.apis.io/trexo-robotics/security/trexo-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trexo-robotics-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.trexorobotics.com/resources/
- group: company
  title: ''
  type: Newsroom
  url: https://www.trexorobotics.com/trexo-news/
- group: commercial
  title: ''
  type: Pricing
  url: https://us.trexorobotics.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://us.trexorobotics.com/contact
- group: company
  title: ''
  type: About
  url: https://us.trexorobotics.com/about
- group: company
  title: ''
  type: Careers
  url: https://us.trexorobotics.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.trexorobotics.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.trexorobotics.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trexorobotics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trexo-robotics
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://us.trexorobotics.com/consumer-health-privacy
coverage:
  checked: '2026-12-24'
  detail: Trexo Robotics sells a pediatric exoskeleton (Trexo Theo) through WordPress and regional marketing sites that link no docs or developer pages, its GitHub org holds only forks of embedded/robotics libraries, and no OpenAPI, GraphQL, MCP or agent card answered on any of its hosts.
  evidence:
  - status: 200
    url: https://www.trexorobotics.com/
  - status: 200
    url: https://us.trexorobotics.com/
  - status: 404
    url: https://www.trexorobotics.com/llms.txt
  - status: 200
    url: https://github.com/trexorobotics
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Trexo Robotics (Trexo Robotics Inc., Mississauga, Ontario; Y Combinator-backed) builds wearable robotic exoskeletons that help children with disabilities and walking impairments, such as cerebral palsy, experience active over-ground walking in clinic and at home. Its Trexo Theo exoskeleton is a prescription powered device that is FDA 510(k) cleared in the United States, sold through regional US and EU sites. Trexo publishes no developer program, public API, SDK or machine-readable contract.
image: https://www.trexorobotics.com/wp-content/uploads/2021/04/trexo-logo-light.png
layout: provider
modified: '2026-12-24'
name: Trexo Robotics
nav: Providers
network: true
overview: 'Trexo Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Exoskeletons, Medical Devices, and Pediatrics.


  Trexo Robotics'' developer surface includes engineering blog, pricing, support, and 12 more developer resources.'
plans:
- name: Trexo Robotics Plans Pricing
  plan_count: 0
  slug: trexo-robotics-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trexo Robotics Domain Security
  slug: trexo-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trexo-robotics
tags:
- Company
- Robotics
- Exoskeletons
- Medical Devices
- Pediatrics
- Rehabilitation
- Healthcare
website: https://www.trexorobotics.com/
---
