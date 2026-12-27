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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PerfAI is an autonomous agentic AppSec and auto-fix platform for AI-built applications, automating privacy, security, and governance.
  name: Perf.ai
  slug: perf-ai
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/perf-ai/plans/perf-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perf-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/perf-ai/rate-limits/perf-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perf-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/perf-ai/finops/perf-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/perf-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://perfai.ai/news/
- group: auth
  href: https://artifacts.apis.io/perf-ai/security/perf-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/perf-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/perf-ai/security/perf-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perf-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PerfAI-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perfai
- group: company
  title: ''
  type: Website
  url: https://perfai.ai/
- group: agent
  title: ''
  type: LlmsText
  url: https://perfai.ai/llms.txt
created: '2025-01-08'
description: PerfAI is an autonomous agentic AppSec and auto-fix platform for AI-built apps, helping teams deliver privacy, security, and governance for APIs and applications.
finops:
- has_sources: false
  method: generated
  name: Perf.ai Finops
  primary_unit: request
  service_category: API
  slug: perf-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/perf-ai.png
layout: provider
modified: '2026-10-06'
name: Perf.ai
nav: Providers
network: true
overview: 'Perf.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, AppSec, Security, Privacy, and Governance.


  Perf.ai''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Perf.ai Plans Pricing
  plan_count: 3
  slug: perf-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Perf.ai Rate Limits
  slug: perf-ai-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perf-ai/perf-ai-2026-06-20T191559.png
security:
- kind: domain-security
  name: Perf.ai Domain Security
  slug: perf-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Perf.ai Vulnerability Disclosure
  slug: perf-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: perf-ai
tags:
- Artificial Intelligence
- AppSec
- Security
- Privacy
- Governance
website: https://perfai.ai/
---
