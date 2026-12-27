---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.worktrace.ai/stories
- group: company
  title: ''
  type: Website
  url: https://worktrace.ai
- group: start
  title: ''
  type: Login
  url: https://app.worktrace.ai/auth/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.worktrace.ai/
- group: design
  href: https://artifacts.apis.io/worktrace-ai/lifecycle/worktrace-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worktrace-ai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/worktrace-ai/security/worktrace-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/worktrace-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/worktrace.ai/trust/qcl3nskv9828t9gnwverf7
- group: design
  href: https://artifacts.apis.io/worktrace-ai/conformance/worktrace-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worktrace-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/worktrace-ai/security/worktrace-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worktrace-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/worktrace-ai/llms/worktrace-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worktrace-ai-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/worktrace-ai/
created: '2026-07-17'
description: Worktrace AI is an enterprise workflow-automation platform that helps organizations discover, reimagine, and automate repetitive work. A desktop application observes work across existing tools to identify high-ROI AI automation opportunities, surfaces process-optimization recommendations aligned with company KPIs, and generates blueprints for building automations on third-party platforms such as n8n, Crew AI, and Asteroid. The 8VC-backed company targets financial services, healthcare, high tech, insurance, logistics, and telecom, and publishes a Vanta trust center covering SOC 2, ISO 27001, HIPAA, and GDPR. No public API or developer documentation is published as of July 2026.
image: https://cdn.prod.website-files.com/6a146bfc2ac1abdd32d3d0c7/6a1d7a90568b0069e8145c52_Open%20Graph%20preview%20-%20Welcome%20Page.png
layout: provider
modified: '2026-10-06'
name: Worktrace AI
nav: Providers
network: true
overview: 'Worktrace AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workflow Automation, Artificial Intelligence, Process Intelligence, and Enterprise.


  Worktrace AI''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 12.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/worktrace-ai/worktrace-ai-2026-09-02T170946.png
security:
- kind: domain-security
  name: Worktrace AI Domain Security
  slug: worktrace-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Worktrace AI Trust Center
  slug: worktrace-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: worktrace-ai
tags:
- Company
- Workflow Automation
- Artificial Intelligence
- Process Intelligence
- Enterprise
- Agents
website: https://worktrace.ai
---
