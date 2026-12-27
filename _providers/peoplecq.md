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
- group: commercial
  href: https://artifacts.apis.io/peoplecq/plans/peoplecq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peoplecq-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/peoplecq/hosts/peoplecq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peoplecq-hosts.yml
- group: build
  href: https://artifacts.apis.io/peoplecq/integrations/peoplecq-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/peoplecq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/peoplecq/vendors/peoplecq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peoplecq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peoplecq/security/peoplecq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peoplecq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.peoplecq.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peoplecq/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PeopleCQ-ek8pd
coverage:
  checked: '2026-12-23'
  detail: peopleCQ's rendered site (homepage, subscription plans, terms, privacy policy) sells a hosted AI recruiting app with no API, docs or developer program, and contract discovery on www., dashboard. (a Metabase instance) and the api. host (302 to peoplecq.com/jobs) found no OpenAPI, GraphQL, MCP or agent card.
  evidence:
  - status: 200
    url: https://www.peoplecq.com/
  - status: 404
    url: https://www.peoplecq.com/subscription-plans
  - status: 302
    url: https://api.peoplecq.com/
  - status: 200
    url: https://dashboard.peoplecq.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: peopleCQ is a Y Combinator-backed AI recruitment platform, provided by NowPay, that writes job descriptions, hosts branded career pages, scores and summarizes resumes with AI, compares candidates, generates targeted interview questions and runs automated AI-led interviews, with Gmail/Outlook mailbox integration. It is sold as a hosted SaaS with a free tier and sales-led paid plans; it publishes no public API or developer program.
layout: provider
modified: '2026-12-23'
name: peopleCQ
nav: Providers
network: true
overview: 'peopleCQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, AI Hiring, Job Descriptions, Candidate Evaluation, and Human Resources.


  peopleCQ''s developer surface includes YouTube channel and 7 more developer resources.'
plans:
- name: peopleCQ Plans Pricing
  plan_count: 3
  slug: peoplecq-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: peopleCQ Rate Limits
  slug: peoplecq-rate-limits
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 18.8
      score: 1.1
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: peopleCQ Domain Security
  slug: peoplecq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: peoplecq
tags:
- Recruiting
- AI Hiring
- Job Descriptions
- Candidate Evaluation
- Human Resources
website: https://www.peoplecq.com/
---
