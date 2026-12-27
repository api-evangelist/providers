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
api_count: 1
apis:
- description: Datrics states on its homepage that its claims and compliance decision engine is "API-first by design", with every capability exposed via secure, versioned REST APIs and claims, medical records and co
  name: Datrics Decision Engine API
  slug: datrics-decision-engine-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/datrics/conformance/datrics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datrics-conformance.yml
- group: other
  href: https://artifacts.apis.io/datrics/hosts/datrics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datrics-hosts.yml
- group: build
  href: https://artifacts.apis.io/datrics/integrations/datrics-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datrics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/datrics/vendors/datrics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datrics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/datrics/security/datrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datrics.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datrics.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datrics.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datrics-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/databorobot
coverage:
  checked: '2026-12-15'
  detail: datrics.ai advertises "secure, versioned REST APIs" for its decision engine but publishes no API reference, contract or docs host (api.datrics.ai and docs.datrics.ai do not resolve, /llms.txt is 404); the only path to the API is the site's contact form that mails hello@datrics.ai.
  evidence:
  - status: 200
    url: https://datrics.ai
  - status: 200
    url: https://datrics.ai/assets/index-2JN6oRKH.js
  - status: 404
    url: https://datrics.ai/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-15'
description: 'Datrics, Inc. (datrics.ai) builds AI decision infrastructure for claims and regulated enterprises: an enterprise-grade decision engine that automates medical coding, healthcare claim adjudication, benefit validation, audit and compliance workflows, with a human-readable rationale and audit trail for every decision. It is designed to be embedded as an AI decision layer inside ERP, claims and enterprise data platforms, ingests claims, medical records and contracts via secure APIs, and deploys as SaaS, private cloud or on-premise. Backed by Y Combinator.'
image: https://datrics.ai/favicon.svg
layout: provider
modified: '2026-12-15'
name: Datrics
nav: Providers
network: true
overview: Datrics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Claims Processing, Healthcare, and Medical Coding.
plans:
- name: Datrics Plans Pricing
  plan_count: 0
  slug: datrics-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Datrics Rate Limits
  slug: datrics-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Datrics Domain Security
  slug: datrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datrics
tags:
- Company
- Artificial Intelligence
- Claims Processing
- Healthcare
- Medical Coding
- Compliance
- Workflow Automation
- Decision Engine
website: https://datrics.ai
---
