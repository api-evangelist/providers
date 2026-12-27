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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/runparagon-com/hosts/runparagon-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/runparagon-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/runparagon-com/integrations/runparagon-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/runparagon-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/runparagon-com/vendors/runparagon-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/runparagon-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/runparagon-com/security/runparagon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runparagon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.runparagon.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runparagon.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runparagon.com/terms
- group: company
  title: ''
  type: Twitter
  url: https://x.com/deployparagon
- group: company
  title: ''
  type: Careers
  url: https://www.runparagon.com/careers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.runparagon.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Paragon's site (www.runparagon.com) markets demo-led AI agents for industrial distributors with no developer docs, API reference, llms.txt or published contract, and the inferred api.runparagon.com root answers a Vercel DEPLOYMENT_NOT_FOUND 404.
  evidence:
  - status: 200
    url: https://www.runparagon.com
  - status: 404
    url: https://www.runparagon.com/llms.txt
  - status: 404
    url: https://api.runparagon.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Paragon (Serix Inc., San Francisco, backed by Y Combinator) builds AI agents for manufacturers and distributors: Forge for customer engagement and upsell/cross-sell campaigns, Surge for order processing (PO and RFQ ingestion into ERPs such as Epicor, Infor, SAP, Oracle NetSuite, Microsoft Dynamics 365 and Sage), and Alloy for demand forecasting. It sells through demos and publishes no public API, developer docs or SDKs.'
image: https://www.runparagon.com/paragon_steel_grey.png
layout: provider
modified: '2026-12-23'
name: Paragon
nav: Providers
network: true
overview: Paragon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Manufacturing, and Distribution.
plans:
- name: Paragon Plans Pricing
  plan_count: 0
  slug: runparagon-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Paragon Rate Limits
  slug: runparagon-com-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Paragon Domain Security
  slug: runparagon-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: runparagon-com
tags:
- Company
- Artificial Intelligence
- AI Agents
- Manufacturing
- Distribution
- Order Processing
- Demand Forecasting
- Industrial Automation
website: https://www.runparagon.com
---
