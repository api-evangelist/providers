---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Packmind captures and governs your development playbook so every AI agent follows your rules consistently, across teams and repos.
  name: Packmind
  slug: packmind
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/packmind/plans/packmind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/packmind-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/packmind/rate-limits/packmind-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/packmind-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/packmind/finops/packmind-finops.yml
  title: ''
  type: FinOps
  url: finops/packmind-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://packmind.com/blog/
- group: auth
  href: https://artifacts.apis.io/packmind/security/packmind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packmind-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PackmindHub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/packmind
- group: company
  title: ''
  type: Website
  url: https://packmind.com/
- group: build
  title: ''
  type: Integrations
  url: https://packmind.com/integrations/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/packmindhub/skillsight
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/packmindhub/demo-use-case-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/packmindhub/packmind
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/packmindhub/coding-agents-matrix
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/packmindhub/packmind-ai-helm-chart
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/packmindhub/marketplace-demo
created: '2026-01-02'
description: Packmind captures and governs your development playbook so every AI agent follows your rules consistently, across teams and repos. It helps teams maintain code quality and consistency standards.
finops:
- has_sources: false
  method: generated
  name: Packmind Finops
  primary_unit: request
  service_category: API
  slug: packmind-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/packmind.png
layout: provider
modified: '2026-10-06'
name: Packmind
nav: Providers
network: true
overview: 'Packmind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Governance, Code Quality, and Development Standards.


  Packmind''s developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: Packmind Plans Pricing
  plan_count: 3
  slug: packmind-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Packmind Rate Limits
  slug: packmind-rate-limits
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 39.3
    operational_transparency: 11.9
  previous_composite: 8.6
  provenance: null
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
screenshot: https://apis.io/screenshots/packmind/packmind-2026-06-20T191315.png
security:
- kind: domain-security
  name: Packmind Domain Security
  slug: packmind-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: packmind
tags:
- AI Governance
- Code Quality
- Development Standards
website: https://packmind.com/
---
