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
    error_semantics: derived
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
  score: 3.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: myjoyu Agentic Access
  operation_count: 2
  slug: myjoyu-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Japanese adult video database API providing performer and work data.
  name: myjoyu Public API
  slug: myjoyu-public-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/myjoyu-com/agentic-access/myjoyu-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myjoyu-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/myjoyu-com/rules/myjoyu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/myjoyu-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/myjoyu-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/myjoyu-com/errors/myjoyu-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myjoyu-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myjoyu-com/conformance/myjoyu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myjoyu-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/myjoyu-com/hosts/myjoyu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myjoyu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myjoyu-com/vendors/myjoyu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myjoyu-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myjoyu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myjoyu.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://myjoyu.com/releases/2026-12
- group: company
  title: ''
  type: Blog
  url: https://myjoyu.com/blog
- group: auth
  href: https://artifacts.apis.io/myjoyu-com/security/myjoyu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myjoyu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myjoyu.com
- group: docs
  title: ''
  type: Documentation
  url: https://myjoyu.com/api/docs
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://myjoyu.com/mcp
  - status: 200
    url: https://myjoyu.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: 'myjoyu is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://myjoyu.com/og-default.png
layout: provider
modified: '2026-12-10'
name: myjoyu
nav: Providers
network: true
overview: 'myjoyu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The myjoyu catalog on APIs.io includes 1 Spectral governance ruleset.


  myjoyu''s developer surface includes changelog, engineering blog, documentation, and 11 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: myjoyu API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: myjoyu-com-rules
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: myjoyu Domain Security
  slug: myjoyu-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: myjoyu-com
tags:
- Company
website: https://myjoyu.com
---
