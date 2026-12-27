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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/truthifi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/truthifi-com/plans/truthifi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truthifi-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/truthifi-com/llms/truthifi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truthifi-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/truthifi-com/well-known/truthifi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truthifi-com-security.txt
- group: agent
  href: https://artifacts.apis.io/truthifi-com/well-known/truthifi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truthifi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/truthifi-com/hosts/truthifi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truthifi-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truthifi.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.truthifi.com/register
- group: auth
  title: ''
  type: Security
  url: https://truthifi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truthifi.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://truthifi.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Truthifi
- group: auth
  href: https://artifacts.apis.io/truthifi-com/security/truthifi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truthifi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truthifi-com/security/truthifi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truthifi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truthifi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://truthifi.com/pricing
- group: other
  title: ''
  type: Features
  url: https://truthifi.com/features
- group: operate
  title: ''
  type: Support
  url: https://truthifi.com/contact
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found; common endpoints on api.truthifi.com all returned 404.
  evidence:
  - status: 404
    url: https://api.truthifi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Truthifi® is an AI‑powered financial intelligence platform that provides real‑time snapshots of users' financial health. It aggregates data from thousands of institutions, offering portfolio monitoring, wealth intelligence, and AI‑driven analysis to help individuals and advisors understand strengths and weaknesses instantly. The service emphasizes data accuracy, privacy, and actionable insights across web, iOS, and Android applications.
image: https://framerusercontent.com/assets/kHnul9WUqzD3HiX6XGIWtNkEE.png
layout: provider
modified: '2026-11-27'
name: Truthifi
nav: Providers
network: true
overview: 'Truthifi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Portfolio Monitoring, Wealth Intelligence, and Data Aggregation.


  Truthifi''s developer surface includes signup flow, pricing, support, and 15 more developer resources.'
plans:
- name: Truthifi Plans Pricing
  plan_count: 1
  slug: truthifi-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 19.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 20.9
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Truthifi Domain Security
  slug: truthifi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Truthifi Vulnerability Disclosure
  slug: truthifi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: truthifi-com
tags:
- Finance
- Artificial Intelligence
- Portfolio Monitoring
- Wealth Intelligence
- Data Aggregation
- Company
website: https://truthifi.com/
---
