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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://spaceflow.eu.trust.site/
- group: auth
  href: https://artifacts.apis.io/spaceflow-technologies-inc/security/spaceflow-technologies-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spaceflow-technologies-inc-trust-center.yml
- group: other
  href: https://artifacts.apis.io/spaceflow-technologies-inc/hosts/spaceflow-technologies-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spaceflow-technologies-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/spaceflow-technologies-inc/vendors/spaceflow-technologies-inc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spaceflow-technologies-inc-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://spaceflow.tech/security
- group: auth
  href: https://artifacts.apis.io/spaceflow-technologies-inc/security/spaceflow-technologies-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spaceflow-technologies-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spaceflow.tech
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spaceflow.tech/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spaceflow.tech/legal/terms-of-service
- group: other
  title: ''
  type: Subprocessors
  url: https://spaceflow.eu.trust.site/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://spaceflow.tech/security
coverage:
  checked: '2026-12-23'
  detail: spaceflow.tech is a JavaScript-rendered marketing site for an AI-native procurement services firm whose only surfaces are Book a demo, a login-gated customer app at app.spaceflow.tech and a trust.site trust center; it publishes no API docs, OpenAPI, SDK, llms.txt or MCP server.
  evidence:
  - status: 200
    url: https://spaceflow.tech/
  - status: 200
    url: https://app.spaceflow.tech/
  - status: 404
    url: https://spaceflow.tech/llms.txt
  - status: 200
    url: https://spaceflow.eu.trust.site/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Spaceflow (legal entity SpaceFlow Technologies, Inc., Y Combinator backed) is an AI-native procurement services company for businesses that make, move and serve physical goods. It runs sourcing, planning and contracting work across a customer's existing ERP, planning tools, email and spreadsheets, with human approval gates, identity passthrough, an append-only audit ledger and on-prem or sovereign deployment options. It publishes no public developer API, SDK or MCP server.
image: https://spaceflow.tech/assets/images/a41DMS3jh46gBPfbwYL2vYMjkbc.png
layout: provider
modified: '2026-12-23'
name: Spaceflow
nav: Providers
network: true
overview: Spaceflow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Supply Chain, Procurement, Workflows, Decision Support, and Sourcing.
plans:
- name: Spaceflow Plans Pricing
  plan_count: 0
  slug: spaceflow-technologies-inc-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spaceflow Domain Security
  slug: spaceflow-technologies-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Spaceflow Trust Center
  slug: spaceflow-technologies-inc-trust-center
  summary_line: ISO 27001
slug: spaceflow-technologies-inc
tags:
- Supply Chain
- Procurement
- Workflows
- Decision Support
- Sourcing
- Artificial Intelligence
website: https://spaceflow.tech
---
