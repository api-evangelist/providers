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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/virtuous/llms/virtuous-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virtuous-llms.txt
- group: other
  href: https://artifacts.apis.io/virtuous/a2a/virtuous-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/virtuous-a2a.yml
- group: agent
  href: https://artifacts.apis.io/virtuous/well-known/virtuous-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/virtuous-well-known.yml
- group: other
  href: https://artifacts.apis.io/virtuous/hosts/virtuous-hosts.yml
  title: ''
  type: Hosts
  url: hosts/virtuous-hosts.yml
- group: other
  href: https://artifacts.apis.io/virtuous/vendors/virtuous-vendors.yml
  title: ''
  type: Vendors
  url: vendors/virtuous-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.virtuous.org/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.virtuous.org/
- group: auth
  title: ''
  type: Security
  url: https://virtuous.org/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://virtuous.org/company/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://virtuous.org/company/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.virtuous.org/momentum/onboarding-guide
- group: auth
  href: https://artifacts.apis.io/virtuous/security/virtuous-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtuous-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://virtuous.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://virtuous.org/api/
- group: docs
  title: ''
  type: Documentation
  url: https://virtuous.org/api/
- group: docs
  title: ''
  type: APIReference
  url: https://virtuous.org/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://virtuous.org/pricing/
- group: company
  title: ''
  type: Blog
  url: https://virtuous.org/blog/
- group: other
  href: https://artifacts.apis.io/virtuous/privacy/virtuous-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virtuous-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.virtuous.org/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.virtuous.org/.well-known/skills/index.json
created: '2026-10-27'
description: Virtuous provides a cloud-based nonprofit CRM platform that helps organizations manage donors, fundraising, volunteer coordination, and AI-driven insights. The solution includes online giving tools, analytics, event management, and a marketplace of integrated applications, aiming to increase donor engagement and operational efficiency for charitable groups.
image: https://virtuous.org/wp-content/uploads/2026/08/Virtuous.jpg
layout: provider
modified: '2026-10-27'
name: Virtuous
nav: Providers
network: true
overview: 'Virtuous is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, CRM, Fundraising, and Software-as-a-Service.


  Virtuous'' developer surface includes support, getting-started guide, documentation, API reference, pricing, engineering blog, and 15 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 23.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virtuous/virtuous-2026-11-03T145845.png
security:
- kind: domain-security
  name: Virtuous Domain Security
  slug: virtuous-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: virtuous
tags:
- Company
- Non-Profit
- CRM
- Fundraising
- Software-as-a-Service
website: https://virtuous.org/
---
