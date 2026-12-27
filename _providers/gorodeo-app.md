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
    error_semantics: derived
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
  score: 3.3
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/gorodeo-app/rules/gorodeo-app-rules.yml
  title: ''
  type: Spectral
  url: rules/gorodeo-app-rules.yml
- group: design
  href: https://artifacts.apis.io/gorodeo-app/errors/gorodeo-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gorodeo-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gorodeo-app/conformance/gorodeo-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gorodeo-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gorodeo-app/llms/gorodeo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gorodeo-app-llms.txt
- group: other
  href: https://artifacts.apis.io/gorodeo-app/a2a/gorodeo-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gorodeo-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gorodeo-app/well-known/gorodeo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gorodeo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/gorodeo-app/hosts/gorodeo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gorodeo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/gorodeo-app/vendors/gorodeo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gorodeo-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.gorodeo.app/introduction/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.gorodeo.app/introduction/legal/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gorodeo.app/introduction/how-rodeo-works
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gorodeo.app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gorodeo
- group: auth
  href: https://artifacts.apis.io/gorodeo-app/security/gorodeo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gorodeo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://gorodeo.app
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gorodeo.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gorodeo.app/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.gorodeo.app/mcp
  - status: 401
    url: https://api.gorodeo.app/mcp
  - status: 200
    url: http://gorodeo.app
  reason: partner-login
  state: gated
created: '2026-10-23'
description: Rodeo was a career‑focused startup that offered job‑search tools and resources to help professionals advance. The platform has now closed, with all user data deleted as of 16 October 2026. Rodeo’s mission was to simplify career progression through a suite of applications and community support.
jsonld:
- class_count: 2
  name: Gorodeo App Context
  property_count: 4
  slug: gorodeo-app-context
layout: provider
modified: '2026-10-23'
name: Rodeo
nav: Providers
network: true
overview: 'Rodeo publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Careers, Job Search, Startups, and Closed.


  The Rodeo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rodeo''s developer surface includes getting-started guide, documentation, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Rodeo API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: gorodeo-app-rules
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 18.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.98
  coverage:
    artifact_dirs: 25
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 7.9
    developer_ergonomics: 27.2
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gorodeo-app/gorodeo-app-2026-11-03T132943.png
security:
- kind: domain-security
  name: Rodeo Domain Security
  slug: gorodeo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gorodeo-app
tags:
- Company
- Careers
- Job Search
- Startups
- Closed
website: http://gorodeo.app
---
