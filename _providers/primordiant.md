---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/primordiant/authentication/primordiant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/primordiant-authentication.yml
- group: operate
  href: https://artifacts.apis.io/primordiant/lifecycle/primordiant-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/primordiant-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/primordiant/lifecycle/primordiant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/primordiant-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/primordiant/hosts/primordiant-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/primordiant-hosts.yml
- group: other
  href: https://artifacts.apis.io/primordiant/vendors/primordiant-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/primordiant-vendors.yml
- group: auth
  href: https://artifacts.apis.io/primordiant/security/primordiant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primordiant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.primordiant.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.primordiant.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.primordiant.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.primordiant.com/contact
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/primordiant
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/primordiant
- group: other
  title: ''
  type: X
  url: https://x.com/primordiant
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.primordiant.com/privacy
coverage:
  checked: '2026-12-23'
  detail: 'Primordiant''s own Terms of Service name an API reached with console-issued API keys, but the service is a waitlist-only beta: no API reference, docs host or contract is public on www.primordiant.com, and the observed api.primordiant.com answers only a JSON ''No route GET /'' error at its root.'
  evidence:
  - status: 200
    url: https://www.primordiant.com/terms
  - status: 404
    url: https://www.primordiant.com/docs
  - status: 404
    url: https://api.primordiant.com/
  - status: 404
    url: https://www.primordiant.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: 'Primordiant, Inc. is a Y Combinator-backed company building Embodied Scientific Intelligence: general-purpose robotic experimentalists that unite scientific reasoning with physical action to observe, hypothesize and run experiments in real research labs. Its beta service spans an account console, a desktop app and command-line tools that drive robots and instruments, installable robot skills, and an API reached with console-issued API keys; access is by waitlist and the API reference is not public.'
image: https://www.primordiant.com/brand/crystal-black-rounded-512.png
layout: provider
modified: '2026-12-23'
name: Primordiant
nav: Providers
network: true
overview: 'Primordiant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Scientific Research, Laboratory Automation, and Artificial Intelligence.


  Primordiant''s developer surface includes authentication, support, and 12 more developer resources.'
plans:
- name: Primordiant Plans Pricing
  plan_count: 0
  slug: primordiant-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Primordiant Authentication
  slug: primordiant-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Primordiant Domain Security
  slug: primordiant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: primordiant
tags:
- Company
- Robotics
- Scientific Research
- Laboratory Automation
- Artificial Intelligence
- Embodied AI
website: https://www.primordiant.com/
---
