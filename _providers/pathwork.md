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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/pathwork/conformance/pathwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pathwork-conformance.yml
- group: other
  href: https://artifacts.apis.io/pathwork/hosts/pathwork-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pathwork-hosts.yml
- group: build
  href: https://artifacts.apis.io/pathwork/integrations/pathwork-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pathwork-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/pathwork/security/pathwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pathwork.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pathwork.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pathwork.com/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://app.pathworklife.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pathworkai
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/pathwork
coverage:
  checked: '2026-12-23'
  detail: 'pathwork.com/platform advertises "API Access: Secure, REST-based API designed for easy integration" but publishes no reference, docs host or spec; every product page routes to Book a Demo, and the only app host (app.pathworklife.com) 302s to an Auth0 login.'
  evidence:
  - status: 200
    url: https://www.pathwork.com/platform
  - status: 200
    url: https://www.pathwork.com/demo
  - status: 302
    url: https://app.pathworklife.com/
  - status: 404
    url: https://www.pathwork.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Pathwork (Pathwork Longevity, Inc.) is an AI platform for the distribution side of life and health insurance, automating how policies are sold, placed and retained. For brokers it offers Case Underwriter, Knowledge Assistant, Medical Data on Demand and a Commissions Engine; for carriers it offers PreQual Manager, Underwriting Workspace and Trial Manager. Its platform page advertises a secure REST-based API and embedding into agent portals, but no API documentation is published; access is arranged through a sales demo.
layout: provider
modified: '2026-12-23'
name: Pathwork
nav: Providers
network: true
overview: Pathwork is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Life Insurance, Health Insurance, Brokerage, and Carrier.
plans:
- name: Pathwork Plans Pricing
  plan_count: 0
  slug: pathwork-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Pathwork Rate Limits
  slug: pathwork-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pathwork Domain Security
  slug: pathwork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pathwork
tags:
- Insurance
- Life Insurance
- Health Insurance
- Brokerage
- Carrier
- AI Platform
- Underwriting
- Distribution
website: https://www.pathwork.com
---
