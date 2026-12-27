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
  score: 16.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Employee development platform API (no public contract discovered)
  name: Hone API
  slug: hone-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/honehq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.honehq.com/
- group: agent
  href: https://artifacts.apis.io/honehq/llms/honehq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honehq-llms.txt
- group: agent
  href: https://artifacts.apis.io/honehq/well-known/honehq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honehq-well-known.yml
- group: other
  href: https://artifacts.apis.io/honehq/hosts/honehq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honehq-hosts.yml
- group: other
  href: https://artifacts.apis.io/honehq/vendors/honehq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honehq-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honehq.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.honehq.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.honehq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honehq.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://honehq.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.honehq.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.honehq.com/classes_v2/all
- group: company
  title: ''
  type: Blog
  url: https://honehq.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.honehq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/honehq
- group: auth
  href: https://artifacts.apis.io/honehq/security/honehq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/honehq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/honehq/security/honehq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honehq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honehq.com
coverage:
  checked: '2026-12-04'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite developer portal presence.
  evidence:
  - status: 200
    url: https://dev.honehq.com/classes_v2/all
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Honehq provides an employee development platform powered by humans and AI. Their solution offers live interactive AI coaching, on‑demand learning experiences, and a catalog of 100+ classes to help employees build leadership and workplace skills. The platform supports membership‑based access, group and 1:1 coaching, private cohort programs, and AI‑driven transformation tools for managers and senior leaders. Honehq aims to deliver impactful live learning at scale for organizations seeking to upskill their workforce through a blend of human expertise and artificial intelligence.
image: https://177c4190.delivery.rocketcdn.me/wp-content/uploads/home-hero-new2.png
layout: provider
modified: '2026-12-03'
name: Hone
nav: Providers
network: true
overview: 'Hone is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Development, Artificial Intelligence, Learning, and Human Resources.


  Hone''s developer surface includes support, engineering blog, documentation, and 16 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 18.8
      score: 18.4
      weight: 0.15
    base: 23.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.48
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 23.5
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honehq/honehq-2026-12-08T214935.png
security:
- kind: domain-security
  name: Hone Domain Security
  slug: honehq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hone Trust Center
  slug: honehq-trust-center
  summary_line: SOC 2
slug: honehq
tags:
- Company
- Employee Development
- Artificial Intelligence
- Learning
- Human Resources
website: https://honehq.com
---
