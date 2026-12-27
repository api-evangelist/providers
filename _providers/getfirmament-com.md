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
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Firmament provides AI‑powered agents that automate business workflows via its platform.
  name: Firmament API
  slug: firmament-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/getfirmament-com/security/getfirmament-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getfirmament-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getfirmament-com/well-known/getfirmament-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getfirmament-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getfirmament-com/well-known/getfirmament-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getfirmament-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getfirmament-com/hosts/getfirmament-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getfirmament-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getfirmament-com/vendors/getfirmament-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getfirmament-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://getfirmament.com/support
- group: auth
  href: https://artifacts.apis.io/getfirmament-com/security/getfirmament-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getfirmament-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getfirmament-com/security/getfirmament-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfirmament-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getfirmament.com/
- group: company
  title: ''
  type: Blog
  url: https://getfirmament.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getfirmament.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getfirmament.com/privacy
- group: other
  title: ''
  type: SignIn
  url: https://platform.getfirmament.com/
- group: auth
  href: https://artifacts.apis.io/getfirmament-com/security/getfirmament-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getfirmament-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getfirmament-com/security/getfirmament-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfirmament-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getfirmament.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://platform.getfirmament.com/mcp
  - status: 200
    url: https://getfirmament.com/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Firmament provides AI‑powered agents that automate business workflows, turning the tools your team already uses into a trusted workforce. Their platform lets companies create, manage, and run custom agents to handle tasks, integrate with existing services, and deliver reliable results, all while maintaining security and compliance.
image: https://getfirmament.com/images/share.jpg
layout: provider
modified: '2026-11-09'
name: Firmament
nav: Providers
network: true
overview: 'Firmament is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Agents, and Workflows.


  Firmament''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 12.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getfirmament-com/getfirmament-com-2026-12-08T212046.png
security:
- kind: domain-security
  name: Firmament Domain Security
  slug: getfirmament-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Firmament Vulnerability Disclosure
  slug: getfirmament-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getfirmament-com
tags:
- Company
- Artificial Intelligence
- Automation
- Agents
- Workflows
website: https://getfirmament.com/
---
