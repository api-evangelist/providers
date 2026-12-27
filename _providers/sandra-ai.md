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
- group: auth
  href: https://artifacts.apis.io/sandra-ai/well-known/sandra-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sandra-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sandra-ai/well-known/sandra-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sandra-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sandra-ai/hosts/sandra-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sandra-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sandra-ai/vendors/sandra-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sandra-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.sandra-ai.com/
- group: company
  title: ''
  type: Website
  url: https://www.sandra-ai.com/
- group: auth
  href: https://artifacts.apis.io/sandra-ai/security/sandra-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandra-ai-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://help.sandra-ai.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sandra-ai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sandra-ai.com/blog
- group: company
  title: ''
  type: AboutUs
  url: https://www.sandra-ai.com/company
- group: operate
  title: ''
  type: Contact
  url: https://www.sandra-ai.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.sandra-ai.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sandra-ai/
created: '2026-12-23'
description: Sandra AI builds AI agents for automotive dealerships. Its agents answer incoming calls around the clock, send leads to sales and service teams, and book appointments in the dealership's scheduling tools. They also handle conversational SMS and WhatsApp, run an AI website chatbot that captures and qualifies leads, and connect to dealership DMS and CRM systems. A web dashboard gives real-time monitoring, KPI reporting and a campaign builder. Sandra AI is backed by Y Combinator.
image: https://www.sandra-ai.com/favicon.svg
layout: provider
modified: '2026-12-23'
name: Sandra AI
nav: Providers
network: true
overview: 'Sandra AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automotive, Dealership, and Voice AI.


  Sandra AI''s developer surface includes documentation, support, engineering blog, and 11 more developer resources.'
plans:
- name: Sandra AI Plans Pricing
  plan_count: 0
  slug: sandra-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Sandra AI Rate Limits
  slug: sandra-ai-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 20.4
      score: 6.3
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 23.8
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sandra AI Domain Security
  slug: sandra-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sandra-ai
tags:
- Company
- Artificial Intelligence
- Automotive
- Dealership
- Voice AI
- Conversational AI
- SMS
- Chatbots
website: https://www.sandra-ai.com/
---
