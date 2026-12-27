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
api_count: 1
apis:
- description: Envoy Global provides immigration management APIs as described in their documentation.
  name: Envoy Global API
  slug: envoy-global-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.envoyglobal.com/trust-center/
- group: agent
  href: https://artifacts.apis.io/envoy-global/llms/envoy-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/envoy-global-llms.txt
- group: other
  href: https://artifacts.apis.io/envoy-global/hosts/envoy-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/envoy-global-hosts.yml
- group: other
  href: https://artifacts.apis.io/envoy-global/vendors/envoy-global-vendors.yml
  title: ''
  type: Vendors
  url: vendors/envoy-global-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.envoyglobal.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.envoyglobal.com/why-envoy-global/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.envoyglobal.com/client/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.envoyglobal.com/
- group: auth
  href: https://artifacts.apis.io/envoy-global/security/envoy-global-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/envoy-global-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/envoy-global/security/envoy-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envoy-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.envoyglobal.com
coverage:
  checked: '2026-12-01'
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.envoyglobal.com/why-envoy-global/pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Envoy Global provides corporate immigration management services, combining legal expertise with technology to help companies hire, manage, and retain global talent. Operating in over 180 countries, they offer work authorizations, business travel support, consular services, and program management, delivering end‑to‑end immigration solutions for enterprises.
image: https://www.envoyglobal.com/wp-content/uploads/2025/04/Home-Page-Hero-social-image.jpg
layout: provider
modified: '2026-12-01'
name: Envoy Global
nav: Providers
network: true
overview: 'Envoy Global is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Immigration, Software-as-a-Service, Global Talent, and Workforce.


  Envoy Global''s developer surface includes pricing, documentation, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Envoy Global Domain Security
  slug: envoy-global-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Envoy Global Trust Center
  slug: envoy-global-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: envoy-global
tags:
- Company
- Immigration
- Software-as-a-Service
- Global Talent
- Workforce
website: https://www.envoyglobal.com
---
