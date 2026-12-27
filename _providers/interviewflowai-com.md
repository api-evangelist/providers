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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for InterviewFlowAI providing interview automation endpoints. Documentation is at https://docs.interviewflowai.com/.
  name: InterviewFlowAI API
  slug: interviewflowai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/interviewflowai-com/plans/interviewflowai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/interviewflowai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/interviewflowai-com/llms/interviewflowai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/interviewflowai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/interviewflowai-com/a2a/interviewflowai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/interviewflowai-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/interviewflowai-com/well-known/interviewflowai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/interviewflowai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/interviewflowai-com/hosts/interviewflowai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/interviewflowai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/interviewflowai-com/vendors/interviewflowai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/interviewflowai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://interviewflowai.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://interviewflowai.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://interviewflowai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://interviewflowai.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.interviewflowai.com/getting-started/setup-your-account
- group: docs
  title: ''
  type: Documentation
  url: https://docs.interviewflowai.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/interviewflowai
- group: auth
  href: https://artifacts.apis.io/interviewflowai-com/security/interviewflowai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interviewflowai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://interviewflowai.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.interviewflowai.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.interviewflowai.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-12'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after exhaustive probing.
  evidence:
  - status: 404
    url: https://api.interviewflowai.com/openapi.json
  - status: 404
    url: https://api.interviewflowai.com/openapi.yaml
  - status: 404
    url: https://api.interviewflowai.com/v1/openapi.json
  - status: 404
    url: https://docs.interviewflowai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: InterviewFlowAI provides AI-powered interview software that automates phone, video, and audio interviews. It generates role‑specific interview scripts, scores candidates with competency breakdowns, and delivers detailed transcripts and scorecards. The platform supports high‑volume hiring, global scaling, and integrates with popular AI assistants, helping recruiters streamline screening and make data‑driven hiring decisions.
image: https://interviewflowai.com/ogimage.jpg
layout: provider
modified: '2026-11-12'
name: InterviewFlowAI
nav: Providers
network: true
overview: 'InterviewFlowAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Hiring, Interview, Automation, and Software-as-a-Service.


  InterviewFlowAI''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: InterviewFlowAI Plans Pricing
  plan_count: 6
  slug: interviewflowai-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.26
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/interviewflowai-com/interviewflowai-com-2026-12-08T221009.png
security:
- kind: domain-security
  name: InterviewFlowAI Domain Security
  slug: interviewflowai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: interviewflowai-com
tags:
- Artificial Intelligence
- Hiring
- Interview
- Automation
- Software-as-a-Service
website: https://interviewflowai.com/
---
