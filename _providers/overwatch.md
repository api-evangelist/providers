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
- group: company
  title: ''
  type: Newsroom
  url: https://www.overwatchdata.ai/assets/press/arjun-bisen.jpg
- group: design
  href: https://artifacts.apis.io/overwatch/conformance/overwatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overwatch-conformance.yml
- group: other
  href: https://artifacts.apis.io/overwatch/hosts/overwatch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/overwatch-hosts.yml
- group: build
  href: https://artifacts.apis.io/overwatch/integrations/overwatch-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/overwatch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/overwatch/vendors/overwatch-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/overwatch-vendors.yml
- group: auth
  href: https://artifacts.apis.io/overwatch/security/overwatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overwatch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.overwatchdata.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.overwatchdata.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.overwatchdata.ai/terms
- group: company
  title: ''
  type: Blog
  url: https://www.overwatchdata.ai/insights
- group: operate
  title: ''
  type: Support
  url: https://www.overwatchdata.ai/contact
- group: start
  title: ''
  type: Login
  url: https://app.overwatchdata.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/overwatchdata/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.overwatchdata.ai/contact?reason=Privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.overwatchdata.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: 'Overwatch Data''s platform page says findings are delivered via API and webhook, but no API reference is published: /docs and /developers 404 on overwatchdata.ai and the only programmatic surface is the customer sign-in app at app.overwatchdata.io, sold through a demo/quote process.'
  evidence:
  - status: 200
    url: https://www.overwatchdata.ai/platform
  - status: 404
    url: https://www.overwatchdata.ai/docs
  - status: 404
    url: https://www.overwatchdata.ai/developers
  - status: 200
    url: https://app.overwatchdata.io/
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Overwatch Data (Overwatch Data, Inc.) builds an AI-native threat intelligence and risk operations platform for cyber, fraud and merchant risk teams. Its AI agents collect signals across the criminal underground, markets and leak sites, investigate cyber and fraud threats, and deliver analyst-validated findings into SIEM, SOAR, case management, Slack, email, webhook or API. Products cover cyber threat intelligence, fraud intelligence, brand protection, VIP and executive protection, and merchant risk. Founded by Arjun Bisen and Zara Perumal and backed by Y Combinator. No public API documentation is published.
image: https://www.overwatchdata.ai/assets/brand/ow_mark.png
layout: provider
modified: '2026-12-23'
name: Overwatch Data
nav: Providers
network: true
overview: 'Overwatch Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Threat Intelligence, Cybersecurity, Fraud Prevention, and Risk Management.


  Overwatch Data''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Overwatch Data Plans Pricing
  plan_count: 0
  slug: overwatch-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Overwatch Data Rate Limits
  slug: overwatch-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Overwatch Data Domain Security
  slug: overwatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: overwatch
tags:
- Company
- Threat Intelligence
- Cybersecurity
- Fraud Prevention
- Risk Management
- Brand Protection
- Artificial Intelligence
website: https://www.overwatchdata.ai/
---
