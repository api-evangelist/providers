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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides licensing, company setup, and compliance solutions for iGaming operators across jurisdictions. Documentation is available at the developer portal but no machine‑readable contract (OpenAPI/Gra
  name: Egaming Services API
  slug: egaming-services-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/egamingservices/hosts/egamingservices-hosts.yml
  title: ''
  type: Hosts
  url: hosts/egamingservices-hosts.yml
- group: other
  href: https://artifacts.apis.io/egamingservices/vendors/egamingservices-vendors.yml
  title: ''
  type: Vendors
  url: vendors/egamingservices-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.egamingservices.com/services/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.egamingservices.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.egamingservices.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.egamingservices.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.egamingservices.com/onboarding/licence
- group: auth
  href: https://artifacts.apis.io/egamingservices/security/egamingservices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/egamingservices-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.egamingservices.com
coverage:
  checked: '2026-12-01'
  detail: The provider’s developer portal contains only HTML pages without any OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://portal.egamingservices.com/onboarding/licence
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: iGaming Services provides licensing, company setup, and compliance solutions across jurisdictions such as Curaçao, Anjouan, and Tuvalu. They assist with AML/KYC, banking, and partner from incorporation to launch, helping operators establish regulated gaming operations worldwide. Their services include licensing acquisition, corporate structuring, compliance consulting, and ongoing support for iGaming businesses.
layout: provider
modified: '2026-11-30'
name: Egamingservices
nav: Providers
network: true
overview: 'Egamingservices is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include iGaming, Licensing, Compliance, AML, and Banking.


  Egamingservices'' developer surface includes getting-started guide and 8 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Egamingservices Domain Security
  slug: egamingservices-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: egamingservices
tags:
- iGaming
- Licensing
- Compliance
- AML
- Banking
website: https://www.egamingservices.com
---
