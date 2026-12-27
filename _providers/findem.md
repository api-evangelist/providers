---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: Assistive AI product that searches Findem's enriched people graph using natural-language attribute queries, returning ranked candidate lists with contact data and outreach workflows.
  name: Findem Talent Sourcing
  slug: talent-sourcing
- description: Outreach and nurture product that automates multi-channel campaigns against Findem-sourced and customer-imported talent pools.
  name: Findem Talent Marketing
  slug: talent-marketing
- description: Specialised sourcing experience focused on senior and executive talent, with longitudinal attribute search across the career graph.
  name: Findem Executive Search
  slug: executive-search
- description: Talent analytics product covering pipeline, diversity, and hiring funnel metrics built on Findem's people graph and customer ATS data.
  name: Findem Analytics
  slug: analytics
- description: Labour market and competitive talent intelligence module surfacing supply, compensation, and movement signals against Findem's enriched datasets.
  name: Findem Market Intelligence
  slug: market-intelligence
- description: Agentic AI worker that drafts, optimises, and distributes job posts based on role requirements and historical performance.
  name: Findem Intelligent Job Post Agent
  slug: intelligent-job-post
- description: Agentic worker that re-engages and converts inbound applicants through personalised outreach and scheduling.
  name: Findem Application Boost Agent
  slug: application-boost
- description: Agentic worker that screens applicants against role criteria, performs structured assessments, and advances qualified candidates.
  name: Findem Screening Agent
  slug: screening-agent
- description: Agentic worker that coordinates interview scheduling across candidate and interviewer calendars.
  name: Findem Scheduling Agent
  slug: scheduling-agent
- description: '"Build AI" service that labels and structures HR data so customers and partners can train and operate their own talent models.'
  name: Findem Data Labeling Engine
  slug: data-labeling-engine
- description: Embedded AI building blocks - including the AI Job Board, Sourcing Copilot, Labeling Engine, agents, and an MCP surface - that partners use to ship Findem-powered talent experiences inside their own p
  name: Findem Embedded AI (AI Job Board, Sourcing Copilot, Agents, MCP)
  slug: embedded-ai
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/findem/plans/findem-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findem-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/findem/rate-limits/findem-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/findem-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/findem/finops/findem-finops.yml
  title: ''
  type: FinOps
  url: finops/findem-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.findem.ai/blog
- group: auth
  href: https://artifacts.apis.io/findem/security/findem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.findem.ai
- group: operate
  title: ''
  type: Contact
  url: https://www.findem.ai/contact-us
- group: company
  title: ''
  type: Partnerships
  url: https://www.findem.ai/partnerships
- group: start
  title: ''
  type: Demo
  url: https://www.findem.ai/request-demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/findemai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.findem.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://findem.ai/.well-known/agent-skills/index.json
created: '2026-05-23'
description: Findem is an AI Talent Intelligence platform that blends assistive AI for sourcing, marketing, executive search, and analytics with agentic AI workers for intelligent job posting, application boost, screening, and scheduling. The company also exposes Embedded AI building blocks (AI Job Board, Sourcing Copilot, Labeling Engine, Agents, and MCP) for partners to ship branded AI hiring experiences. Findem is sold enterprise-direct; ATS, HRIS, and partner integrations are gated rather than offered through a public self-serve developer portal.
finops:
- has_sources: false
  method: generated
  name: Findem Finops
  primary_unit: ''
  service_category: API
  slug: findem-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/findem.png
layout: provider
modified: '2026-10-06'
name: Findem
nav: Providers
network: true
overview: 'Findem is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Talent Intelligence, AI Sourcing, Talent Analytics, AI Agents, and Embedded AI.


  Findem''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Findem Plans Pricing
  plan_count: 1
  slug: findem-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Findem Rate Limits
  slug: findem-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 12.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/findem/findem-2026-06-20T181216.png
security:
- kind: domain-security
  name: Findem Domain Security
  slug: findem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: findem
tags:
- Talent Intelligence
- AI Sourcing
- Talent Analytics
- AI Agents
- Embedded AI
- Human Resources
website: https://www.findem.ai
---
