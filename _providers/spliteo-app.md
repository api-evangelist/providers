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
api_count: 1
apis:
- description: Spliteo provides a free expense-splitting API documented on their website, but no machine‑readable contract was found.
  name: Spliteo API
  slug: spliteo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/spliteo-app/well-known/spliteo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spliteo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/spliteo-app/hosts/spliteo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spliteo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/spliteo-app/vendors/spliteo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spliteo-app-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Spliteo
- group: auth
  href: https://artifacts.apis.io/spliteo-app/security/spliteo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spliteo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spliteo.app/
- group: company
  title: ''
  type: Blog
  url: https://www.spliteo.app/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.spliteo.app/register
- group: start
  title: ''
  type: Login
  url: https://www.spliteo.app/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spliteo.app/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spliteo.app/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://www.spliteo.app/register
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered despite documentation pages.
  evidence:
  - status: 404
    url: https://api.spliteo.app/openapi.json
  - status: 404
    url: https://api.spliteo.app/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Spliteo provides a free app that helps friends, roommates, and families split expenses, track budgets, and set financial goals. It supports multi‑currency groups and includes an AI assistant for budgeting insights. Users can create shared expense groups, manage bills, and monitor spending in real time, all without cost.
image: https://www.spliteo.app/og-image.png
layout: provider
modified: '2026-11-25'
name: Spliteo
nav: Providers
network: true
overview: 'Spliteo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Expense Management, Personal Finance, Budgeting, and AI Assistant.


  Spliteo''s developer surface includes engineering blog, getting-started guide, signup flow, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 14.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spliteo Domain Security
  slug: spliteo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spliteo-app
tags:
- Fintech
- Expense Management
- Personal Finance
- Budgeting
- AI Assistant
- Free App
website: https://spliteo.app/
---
