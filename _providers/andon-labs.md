---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/andon-labs/security/andon-labs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/andon-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/andon-labs/well-known/andon-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/andon-labs-security.txt
- group: agent
  href: https://artifacts.apis.io/andon-labs/well-known/andon-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andon-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/andon-labs/hosts/andon-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/andon-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/andon-labs/vendors/andon-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/andon-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/andon-labs/security/andon-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/andon-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/andon-labs/security/andon-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andon-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andonlabs.com/
- group: company
  title: ''
  type: Blog
  url: https://andonlabs.com/publications
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andonlabs.com/privacy
created: '2026-12-09'
description: Andon Labs is an AI safety lab, backed by Y Combinator, that develops custom real-world evaluations for frontier AI models. It studies and deploys AI in autonomous organizations run without humans in the loop, such as Andon Market (an AI-run retail store in San Francisco), Andon Café in Stockholm and Andon FM, and publishes simulation benchmarks including Vending-Bench, Blueprint-Bench, Butter-Bench and Drone-Bench. It is also building Pion, a waitlisted platform of agents and tools for running and growing real businesses autonomously.
image: https://andonlabs.com/og-image.webp
layout: provider
modified: '2026-12-09'
name: Andon Labs
nav: Providers
network: true
overview: 'Andon Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Safety, AI Evaluations, and Benchmarks.


  Andon Labs'' developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Andon Labs Plans Pricing
  plan_count: 0
  slug: andon-labs-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Andon Labs Rate Limits
  slug: andon-labs-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Andon Labs Domain Security
  slug: andon-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Andon Labs Vulnerability Disclosure
  slug: andon-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: andon-labs
tags:
- Company
- Artificial Intelligence
- AI Safety
- AI Evaluations
- Benchmarks
- Autonomous Agents
- Research
website: https://andonlabs.com/
---
