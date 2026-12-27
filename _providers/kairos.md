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
- group: other
  href: https://artifacts.apis.io/kairos/hosts/kairos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kairos-hosts.yml
- group: other
  href: https://artifacts.apis.io/kairos/vendors/kairos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kairos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kairos/security/kairos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kairos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withkairos.co/
- group: company
  title: ''
  type: About
  url: https://www.withkairos.co/about
- group: company
  title: ''
  type: Blog
  url: https://www.withkairos.co/research
- group: company
  title: ''
  type: Careers
  url: https://www.withkairos.co/careers
- group: start
  title: ''
  type: Login
  url: https://app.withkairos.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withkairos.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withkairos.co/pp
- group: other
  title: ''
  type: Email
  url: mailto:team@withkairos.co
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withkairos/
- group: other
  title: ''
  type: X
  url: https://x.com/with_kairos
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/janus
created: '2026-12-17'
description: Kairos (legal entity Janus AI, Inc., a Y Combinator company) builds specialized AI systems for enterprises in regulated, critical industries. It turns frontier models into reliable, private and sovereign agents by learning a customer's rules and processes from its operators and deploying inside the customer's own environment, and publishes research such as Telos, a learning layer for long-horizon AI workflows benchmarked on tau-bench. No public developer API or documentation was found on its site.
image: https://www.withkairos.co/logo.png
layout: provider
modified: '2026-12-17'
name: Kairos
nav: Providers
network: true
overview: 'Kairos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Enterprise AI, and Regulated Industries.


  Kairos'' developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Kairos Plans Pricing
  plan_count: 0
  slug: kairos-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Kairos Rate Limits
  slug: kairos-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kairos Domain Security
  slug: kairos-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kairos
tags:
- Company
- Artificial Intelligence
- AI Agents
- Enterprise AI
- Regulated Industries
- Y Combinator
website: https://www.withkairos.co/
---
