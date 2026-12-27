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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/finastra/well-known/finastra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finastra-well-known.yml
- group: other
  href: https://artifacts.apis.io/finastra/hosts/finastra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finastra-hosts.yml
- group: other
  href: https://artifacts.apis.io/finastra/vendors/finastra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finastra-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finastra.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.finastra.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finastra.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/finastra/security/finastra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finastra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finastra.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI or other machine-readable API contract was found at the API host and no documentation host is known.
  evidence:
  - status: 0
    url: https://api.finastra.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Finastra provides a broad portfolio of financial software solutions and platforms for banks, credit unions, and other financial institutions. Their offerings include core banking, payments, lending, treasury, and digital banking services, enabling institutions to accelerate product launches, integrate open banking, and scale in the cloud. Finastra aims to help financial organizations stay competitive by delivering innovative technology, extensive APIs, and a developer ecosystem that supports rapid development and integration across the financial services landscape.
image: https://www.finastra.com/themes/custom/themekit/logo-v2.png
layout: provider
modified: '2026-12-01'
name: Finastra
nav: Providers
network: true
overview: 'Finastra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Payments, and Lending.


  Finastra''s developer surface includes support and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 20.4
      score: 14.1
      weight: 0.15
    base: 8.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.32
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finastra Domain Security
  slug: finastra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finastra
tags:
- Company
- Banking
- Payments
- Lending
website: https://www.finastra.com
---
