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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/myssagent-com/plans/myssagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myssagent-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://myssagent.com/security
- group: agent
  href: https://artifacts.apis.io/myssagent-com/llms/myssagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myssagent-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/myssagent-com/well-known/myssagent-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myssagent-com-security.txt
- group: agent
  href: https://artifacts.apis.io/myssagent-com/well-known/myssagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myssagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/myssagent-com/hosts/myssagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myssagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myssagent-com/vendors/myssagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myssagent-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myssagent.com/terms
- group: auth
  title: ''
  type: Security
  url: https://myssagent.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myssagent.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://myssagent.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://myssagent.com/press
- group: company
  title: ''
  type: Blog
  url: https://myssagent.com/blog
- group: auth
  href: https://artifacts.apis.io/myssagent-com/security/myssagent-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/myssagent-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/myssagent-com/security/myssagent-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/myssagent-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myssagent-com/security/myssagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myssagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myssagent.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://myssagent.com/api/mcp
  - status: 200
    url: https://myssagent.com/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MySSAgent provides an AI‑driven Social Security claiming platform that helps individuals and couples optimize their benefits. Founded by Patrice Ayling with her mother Jacqueline Payne, a Registered Social Security Analyst, the service runs thousands of scenario combinations to deliver personalized recommendations in minutes, without storing Social Security numbers. The platform aims to make expert‑level guidance accessible to all Americans.
image: https://myssagent.com/og-image.png
layout: provider
modified: '2026-11-18'
name: MySSAgent
nav: Providers
network: true
overview: 'MySSAgent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Social Security, Finance, and Healthcare.


  MySSAgent''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: MySSAgent Plans Pricing
  plan_count: 3
  slug: myssagent-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    base: 20.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MySSAgent Domain Security
  slug: myssagent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MySSAgent Vulnerability Disclosure
  slug: myssagent-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: MySSAgent Trust Center
  slug: myssagent-com-trust-center
  summary_line: SOC 2
slug: myssagent-com
tags:
- Company
- Artificial Intelligence
- Social Security
- Finance
- Healthcare
website: https://myssagent.com/
---
