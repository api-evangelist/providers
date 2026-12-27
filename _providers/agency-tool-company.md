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
  href: https://artifacts.apis.io/agency-tool-company/llms/agency-tool-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agency-tool-company-llms.txt
- group: other
  href: https://artifacts.apis.io/agency-tool-company/hosts/agency-tool-company-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agency-tool-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/agency-tool-company/vendors/agency-tool-company-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agency-tool-company-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://agencytool.com/blog/
- group: auth
  href: https://artifacts.apis.io/agency-tool-company/security/agency-tool-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agency-tool-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agencytool.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://agencytool.com/mcp
  - status: 403
    url: https://deploy.agencytool.com/mcp
  - status: 200
    url: https://agencytool.com
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: Agency Tool Company provides over-the-air software updates and fleet management infrastructure tailored for robotics. Their platform enables rapid deployment of code, containers, and configuration to field robots, accelerating development cycles and reducing downtime. With support for diverse stacks, including Docker images and custom binaries, they offer resumable downloads, delta compression, and robust observability hooks, helping robotics teams ship updates 20x faster than traditional methods. The service includes a developer-friendly CLI, web interface, and integrations with CI/CD pipelines, positioning Agency Tool Company as a foundational tool for modern robotics operations.
image: https://agencytool.com/assets/og-card.bf53f37d65ec.gif
layout: provider
modified: '2026-12-06'
name: Agency Tool Company
nav: Providers
network: true
overview: 'Agency Tool Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Over-the-Air Updates, Fleet Management, Embedded Compute, and Deployment.


  Agency Tool Company''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agency-tool-company/agency-tool-company-2026-12-08T091518.png
security:
- kind: domain-security
  name: Agency Tool Company Domain Security
  slug: agency-tool-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agency-tool-company
tags:
- Robotics
- Over-the-Air Updates
- Fleet Management
- Embedded Compute
- Deployment
website: https://agencytool.com
---
