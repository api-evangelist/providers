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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/delegate/integrations/delegate-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/delegate-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/delegate/llms/delegate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delegate-llms.txt
- group: other
  href: https://artifacts.apis.io/delegate/a2a/delegate-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/delegate-a2a.yml
- group: agent
  href: https://artifacts.apis.io/delegate/well-known/delegate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delegate-well-known.yml
- group: other
  href: https://artifacts.apis.io/delegate/hosts/delegate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delegate-hosts.yml
- group: other
  href: https://artifacts.apis.io/delegate/vendors/delegate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delegate-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.delegateai.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/delegate/security/delegate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delegate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.delegateai.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.delegateai.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.delegateai.app/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.delegateai.app/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.delegateai.app/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.delegateai.app/
- group: other
  title: ''
  type: Feedback
  url: https://feedback.delegateai.app/
- group: operate
  title: ''
  type: Support
  url: mailto:support@delegateai.app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.delegateai.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.delegateai.app/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/delegateai
coverage:
  checked: '2026-12-15'
  detail: docs.delegateai.app is end-user product documentation (26 pages, none on an API), and the only OpenAPI it links (api-reference/openapi.json) is Mintlify's unmodified "OpenAPI Plant Store" sample with servers[] http://sandbox.mintlify.com, so Delegate publishes no API contract or developer program.
  evidence:
  - status: 200
    url: https://docs.delegateai.app/api-reference/openapi.json
  - status: 200
    url: https://docs.delegateai.app/llms-full.txt
  - status: 200
    url: https://docs.delegateai.app/llms.txt
  - status: 404
    url: https://api.delegateai.app/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: 'Delegate (Delegate AI, Inc.) builds an AI teammate for sales organizations, positioned as the admin layer for every account executive: a delegate handles email, CRM updates and follow-ups so reps can spend their time where deals close. Its documentation covers delegates, initiatives, a shared activity feed, the Delegate Brain (identity, tasks, memory, skills, schedules), canvases and integrations with tools such as Gmail, Outlook, Google Calendar, Slack, Zoom, Salesforce, HubSpot and Gong. Felicis lists Delegate in its portfolio as a seed-stage AI company ("Making sales orgs completely AI-native").'
image: https://www.delegateai.app/delegate-logo.png
layout: provider
modified: '2026-12-15'
name: Delegate
nav: Providers
network: true
overview: 'Delegate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Sales, and Sales Automation.


  Delegate''s developer surface includes API reference, documentation, getting-started guide, support, and 15 more developer resources.'
plans:
- name: Delegate Plans Pricing
  plan_count: 0
  slug: delegate-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Delegate Rate Limits
  slug: delegate-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 20.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Delegate Domain Security
  slug: delegate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: delegate
tags:
- Company
- Artificial Intelligence
- AI Agents
- Sales
- Sales Automation
- CRM
- Productivity
website: https://www.delegateai.app/
---
