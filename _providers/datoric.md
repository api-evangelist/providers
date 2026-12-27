---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: agent
  href: https://artifacts.apis.io/datoric/llms/datoric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datoric-llms.txt
- group: other
  href: https://artifacts.apis.io/datoric/hosts/datoric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datoric-hosts.yml
- group: other
  href: https://artifacts.apis.io/datoric/vendors/datoric-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datoric-vendors.yml
- group: auth
  href: https://artifacts.apis.io/datoric/security/datoric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datoric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datoric.com
- group: start
  title: ''
  type: Login
  url: https://console.datoric.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datoric.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datoric.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.datoric.com/security
- group: other
  title: ''
  type: Licensing
  url: https://www.datoric.com/licensing
- group: other
  title: ''
  type: Datasets
  url: https://www.datoric.com/datasets
- group: company
  title: ''
  type: Careers
  url: https://www.datoric.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datoric-ai
- group: other
  title: ''
  type: X
  url: https://x.com/DatoricAI
created: '2026-12-15'
description: Datoric is a Y Combinator-backed training-data company for physical AI and computer-use agents. It licenses ethically sourced datasets and runs custom collections, including egocentric video of household and workplace tasks, bimanual UMI manipulation demonstrations, robot teleoperation recordings with synchronized states and actions, tactile glove data, and browser and desktop traces (CUA traces) with screen recordings, timestamped actions and outcomes. Customers manage projects, QA, deliveries and samples through the Datoric Console.
image: https://www.datoric.com/icon.png
layout: provider
modified: '2026-12-15'
name: Datoric
nav: Providers
network: true
overview: Datoric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Training Data, Robotics, and Datasets.
plans:
- name: Datoric Plans Pricing
  plan_count: 0
  slug: datoric-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Datoric Rate Limits
  slug: datoric-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Datoric Domain Security
  slug: datoric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datoric
tags:
- Company
- Artificial Intelligence
- Training Data
- Robotics
- Datasets
- Computer Use Agents
- Physical AI
website: https://www.datoric.com
---
