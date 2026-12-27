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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/autobrains/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/autobrains/hosts/autobrains-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/autobrains-hosts.yml
- group: other
  href: https://artifacts.apis.io/autobrains/vendors/autobrains-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/autobrains-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autobrains.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autobrains.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://autobrains.ai/newsroom
- group: auth
  href: https://artifacts.apis.io/autobrains/security/autobrains-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autobrains-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autobrains/security/autobrains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autobrains-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autobrains.ai
coverage:
  checked: '2026-12-19'
  detail: Autobrains provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://autobrains.ai
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: Autobrains is an AI-driven autonomous driving technology company based in Europe, developing affordable agentic AI solutions for advanced driver-assistance systems (ADAS) and fully automated driving. The company offers a suite of AI-powered perception, planning, and control modules, targeting automotive manufacturers and fleet operators. Autobrains focuses on scalable, safety‑critical AI that can be integrated into existing vehicle platforms, aiming to accelerate the deployment of autonomous vehicles worldwide.
layout: provider
modified: '2026-09-26'
name: Autobrains
nav: Providers
network: true
overview: Autobrains is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Autonomous Driving, Automotive, and AI Agents.
random_paper: 0
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 46.4
    operational_transparency: 9.5
  previous_composite: 4.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autobrains/autobrains-2026-10-11T100916.png
security:
- kind: domain-security
  name: Autobrains Domain Security
  slug: autobrains-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Autobrains Vulnerability Disclosure
  slug: autobrains-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: autobrains
tags:
- Company
- Artificial Intelligence
- Autonomous Driving
- Automotive
- AI Agents
website: https://autobrains.ai
---
