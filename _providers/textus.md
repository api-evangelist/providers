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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Textus Webhooks
  slug: textus-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/textus/plans/textus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/textus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/textus/asyncapi/textus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/textus-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/textus/llms/textus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/textus-llms.txt
- group: auth
  href: https://artifacts.apis.io/textus/well-known/textus-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/textus-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/textus/well-known/textus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/textus-well-known.yml
- group: other
  href: https://artifacts.apis.io/textus/hosts/textus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/textus-hosts.yml
- group: other
  href: https://artifacts.apis.io/textus/vendors/textus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/textus-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.textus.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://textus.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://textus.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://textus.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://textus.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://textus.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.textus.com/
- group: auth
  href: https://artifacts.apis.io/textus/security/textus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://textus.com/
coverage:
  checked: '2026-12-23'
  detail: The developer tools page provides documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec.
  evidence:
  - status: 200
    url: https://textus.com/developer-tools
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TextUs provides a business texting platform designed for recruiting and HR teams, enabling two‑way SMS, RCS, WhatsApp and mobile app communication. The service integrates with ATS, HRIS and CRM systems, offering AI‑powered smart delivery, analytics, and automation to improve candidate engagement and workforce coordination. It supports 10DLC, toll‑free, short‑code and landline texting, with flexible volume‑based pricing and white‑label solutions for partners.
image: https://cdn.prod.website-files.com/6816e38139ff56ba4bf00dcf/6816edc432c13773943708a0_tu-opengraph.png
layout: provider
modified: '2026-12-23'
name: TextUs
nav: Providers
network: true
overview: 'TextUs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Human Resources, Staffing, Workforce, and Messaging.


  The TextUs catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  TextUs'' developer surface includes support, pricing, getting-started guide, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: TextUs Plans Pricing
  plan_count: 2
  slug: textus-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 18.8
      score: 17.0
      weight: 0.15
    base: 31.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 16.7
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
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TextUs Domain Security
  slug: textus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: textus
tags:
- Recruiting
- Human Resources
- Staffing
- Workforce
- Messaging
- Automation
- Analytics
- Integration
website: https://textus.com/
---
