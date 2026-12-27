---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 4.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/runlog-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/runlog-org/security/runlog-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/runlog-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runlog-org/authentication/runlog-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runlog-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runlog-org/well-known/runlog-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runlog-org-security.txt
- group: agent
  href: https://artifacts.apis.io/runlog-org/well-known/runlog-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runlog-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/runlog-org/hosts/runlog-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runlog-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/runlog-org/vendors/runlog-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runlog-org-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runlog.org/datenschutz/
- group: auth
  href: https://artifacts.apis.io/runlog-org/security/runlog-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runlog-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runlog-org/security/runlog-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runlog-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runlog.org/
- group: company
  title: ''
  type: Blog
  url: https://runlog.org/blog/
- group: auth
  title: ''
  type: TrustAndSecurity
  url: https://runlog.org/trust/
- group: start
  title: ''
  type: GettingStarted
  url: https://runlog.org/quickstart/
- group: start
  title: ''
  type: SignUp
  url: https://runlog.org/register/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runlog-org
created: '2026-11-24'
description: Runlog is a cross‑org registry of verified knowledge about third‑party APIs, frameworks, and protocols, delivered to coding agents via MCP. It complements team‑memory tools, providing structured, machine‑applicable entries about external dependencies, while ensuring privacy and security of submitted data.
layout: provider
modified: '2026-11-24'
name: Runlog
nav: Providers
network: true
overview: 'Runlog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include API Registry, Knowledge Base, Machine Learning, Developer Tools, and Open Source.


  Runlog''s developer surface includes authentication, engineering blog, getting-started guide, signup flow, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 17.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Runlog Authentication
  slug: runlog-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Runlog Domain Security
  slug: runlog-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Runlog Vulnerability Disclosure
  slug: runlog-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: runlog-org
tags:
- API Registry
- Knowledge Base
- Machine Learning
- Developer Tools
- Open Source
website: https://runlog.org/
---
