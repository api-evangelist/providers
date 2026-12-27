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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.opencall.ai/
- group: commercial
  href: https://artifacts.apis.io/opencall/plans/opencall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencall-plans-pricing.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opencall.ai/
- group: design
  href: https://artifacts.apis.io/opencall/lifecycle/opencall-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opencall-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opencall/conformance/opencall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opencall-conformance.yml
- group: other
  href: https://artifacts.apis.io/opencall/hosts/opencall-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opencall-hosts.yml
- group: build
  href: https://artifacts.apis.io/opencall/integrations/opencall-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opencall-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opencall/vendors/opencall-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opencall-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://opencall.ai
- group: auth
  href: https://artifacts.apis.io/opencall/security/opencall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencall-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://opencall.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://opencall.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://support.opencall.ai/tickets-view/
- group: operate
  title: ''
  type: Contact
  url: https://opencall.ai/contacts
- group: start
  title: ''
  type: Login
  url: https://app.opencall.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opencall.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opencall.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opencall-ai/
- group: other
  title: ''
  type: X
  url: https://twitter.com/OpenCall_AI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opencall.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: OpenCall sells AI phone and text agents to medical practices per location and builds EHR integrations as a service; opencall.ai has no docs, API reference or developer program (dev.opencall.ai is a byte-identical mirror of the marketing site, /docs is 404), app.opencall.ai redirects to a login, and no OpenAPI, GraphQL, MCP or agent card answered on any of its hosts.
  evidence:
  - status: 200
    url: https://opencall.ai
  - status: 200
    url: https://dev.opencall.ai/
  - status: 404
    url: https://opencall.ai/docs
  - status: 404
    url: https://opencall.ai/integrations
  - status: 302
    url: https://app.opencall.ai
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: OpenCall (OpenCall.ai, San Francisco; backed by Y Combinator) provides AI voice and text agents for medical practices. Its agents answer inbound calls, texts, faxes and webchat, book appointments into the practice schedule, run reminder, recall and no-show follow-up campaigns, and hand staff the recording, transcript and next step, connecting to practice systems such as Epic, athenahealth and Dentrix. OpenCall states it is SOC 2 Type II audited and HIPAA compliant, and is sold per location. It publishes no public developer API.
image: https://opencall.ai/social/share.png
layout: provider
modified: '2026-12-23'
name: OpenCall
nav: Providers
network: true
overview: 'OpenCall is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Voice AI, AI Agents, and Call Center.


  OpenCall''s developer surface includes documentation, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: OpenCall Plans Pricing
  plan_count: 3
  slug: opencall-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 12.1
      score: 15.4
      weight: 0.15
    base: 24.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenCall Domain Security
  slug: opencall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opencall
tags:
- Company
- Healthcare
- Voice AI
- AI Agents
- Call Center
- SMS
- Appointment Scheduling
- Patient Engagement
website: https://opencall.ai
---
