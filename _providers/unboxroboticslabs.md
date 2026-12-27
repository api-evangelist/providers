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
- group: agent
  href: https://artifacts.apis.io/unboxroboticslabs/llms/unboxroboticslabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unboxroboticslabs-llms.txt
- group: other
  href: https://artifacts.apis.io/unboxroboticslabs/hosts/unboxroboticslabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unboxroboticslabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/unboxroboticslabs/vendors/unboxroboticslabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unboxroboticslabs-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unboxrobotics
- group: auth
  href: https://artifacts.apis.io/unboxroboticslabs/security/unboxroboticslabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unboxroboticslabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unboxrobotics.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unboxrobotics.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unboxrobotics.com/terms-of-services
- group: company
  title: ''
  type: Blog
  url: https://unboxrobotics.com/blogs
- group: company
  title: ''
  type: Newsroom
  url: https://unboxrobotics.com/newsroom
- group: other
  title: ''
  type: Image
  url: https://unboxrobotics.com/og-default.jpg
coverage:
  checked: '2026-12-25'
  detail: Unbox Robotics provides warehouse automation hardware and services but does not expose a public API.
  evidence:
  - status: 200
    url: https://unboxrobotics.com
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Unbox Robotics provides advanced warehouse automation solutions, including robotic sortation systems and AI-driven inventory management. Their technology aims to increase space density, speed of installation, and ROI for logistics operators. The company serves global clients across various industries, offering modular hardware, software integration, and consulting services to modernize warehousing operations.
image: https://unboxrobotics.com/og-default.jpg
layout: provider
modified: '2026-12-24'
name: Unbox Robotics
nav: Providers
network: true
overview: 'Unbox Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Warehouse Automation, Robotics, Artificial Intelligence, Logistics, and Software-as-a-Service.


  Unbox Robotics'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unbox Robotics Domain Security
  slug: unboxroboticslabs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: unboxroboticslabs
tags:
- Warehouse Automation
- Robotics
- Artificial Intelligence
- Logistics
- Software-as-a-Service
website: https://unboxrobotics.com
---
