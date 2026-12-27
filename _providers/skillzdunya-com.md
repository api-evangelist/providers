---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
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
  score: 2.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SkillzDunya Agentic Access
  operation_count: 1
  slug: skillzdunya-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read‑only API providing verified job advertisements in Pakistan. Supports filtering by city, organization, qualification, etc. Free key required for bulk access.
  name: SkillzDunya Jobs API
  slug: skillzdunya-jobs-api
artifact_total: 6
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillzdunya.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/skillzdunya-com/agentic-access/skillzdunya-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skillzdunya-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/skillzdunya-com/plans/skillzdunya-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillzdunya-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillzdunya-com/rules/skillzdunya-com-rules.yml
  title: ''
  type: Spectral
  url: rules/skillzdunya-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/skillzdunya-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skillzdunya-com/conformance/skillzdunya-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillzdunya-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skillzdunya-com/llms/skillzdunya-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillzdunya-com-llms.txt
- group: other
  href: https://artifacts.apis.io/skillzdunya-com/hosts/skillzdunya-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillzdunya-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Skillzdunya
- group: company
  title: ''
  type: Blog
  url: https://skillzdunya.com/blog
- group: auth
  href: https://artifacts.apis.io/skillzdunya-com/security/skillzdunya-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillzdunya-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillzdunya.com
- group: docs
  title: ''
  type: Documentation
  url: https://skillzdunya.com/api-access
- group: docs
  title: ''
  type: APIReference
  url: https://skillzdunya.com/api/v1/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skillzdunya.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://skillzdunya.com/pricing
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://skillzdunya.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-12'
description: SkillzDunya is a Pakistan‑based job portal that aggregates verified government and private job advertisements across the country. It offers searchable listings filtered by qualification, city, gender, and sector, providing reliable, up‑to‑date career information for job seekers.
image: https://skillzdunya.com/assets/images/og-default.jpg
layout: provider
modified: '2026-12-12'
name: SkillzDunya
nav: Providers
network: true
overview: 'SkillzDunya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Pakistan, and Government.


  The SkillzDunya catalog on APIs.io includes 1 Spectral governance ruleset.


  SkillzDunya''s developer surface includes engineering blog, documentation, API reference, pricing, and 12 more developer resources.'
plans:
- name: SkillzDunya Plans Pricing
  plan_count: 4
  slug: skillzdunya-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: SkillzDunya API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: skillzdunya-com-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 13.3
      score: 14.8
      weight: 0.15
    base: 23.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SkillzDunya Domain Security
  slug: skillzdunya-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: jobs
  slug: skillzdunya-com-jobs
  url: https://artifacts.apis.io/skillzdunya-com/skills/skillzdunya-com-jobs.md
slug: skillzdunya-com
tags:
- Company
- Job
- Pakistan
- Government
website: https://skillzdunya.com
---
