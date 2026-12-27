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
- description: Treasury and liquidity management API (no public machine‑readable spec discovered)
  name: Hazeltree API
  slug: hazeltree-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hazeltree.com/
- group: design
  href: https://artifacts.apis.io/hazeltree/conformance/hazeltree-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hazeltree-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hazeltree/well-known/hazeltree-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hazeltree-well-known.yml
- group: other
  href: https://artifacts.apis.io/hazeltree/hosts/hazeltree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hazeltree-hosts.yml
- group: other
  href: https://artifacts.apis.io/hazeltree/vendors/hazeltree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hazeltree-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hazeltree.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hazeltree.com/legal/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://hazeltree.com/team/tim-smith
- group: auth
  href: https://artifacts.apis.io/hazeltree/security/hazeltree-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hazeltree-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hazeltree/security/hazeltree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hazeltree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hazeltree.com/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on hazeltree.com or api.hazeltree.com.
  evidence:
  - status: 404
    url: https://hazeltree.com/openapi.json
  - status: failed to connect
    url: https://api.hazeltree.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hazeltree provides treasury and liquidity management solutions for hedge funds, private markets and fund administrators. Its platform offers cash management, margin replication, data insights, and automated sweeps, helping investment managers reduce risk, increase returns, and gain real‑time visibility into cash and collateral. Over 500 sophisticated investment firms with more than $4 trillion in client assets rely on Hazeltree’s cloud‑based services to streamline treasury operations and optimize liquidity across global markets.
image: https://cdn.sanity.io/images/882clh4e/production/df8cecc6e6abbf831bbc8b4a0bff0eeb44dc753d-1897x938.png?w=600&auto=format
layout: provider
modified: '2026-12-03'
name: Hazeltree
nav: Providers
network: true
overview: Hazeltree is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Treasury, Liquidity, Hedge Funds, and Financial Services.
random_paper: 4
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 14.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hazeltree/hazeltree-2026-12-08T214011.png
security:
- kind: domain-security
  name: Hazeltree Domain Security
  slug: hazeltree-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hazeltree Trust Center
  slug: hazeltree-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: hazeltree
tags:
- Company
- Treasury
- Liquidity
- Hedge Funds
- Financial Services
website: https://hazeltree.com/
---
