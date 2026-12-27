---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/csvgateway/plans/csvgateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/csvgateway-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/csvgateway/conformance/csvgateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/csvgateway-conformance.yml
- group: other
  href: https://artifacts.apis.io/csvgateway/hosts/csvgateway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/csvgateway-hosts.yml
- group: other
  href: https://artifacts.apis.io/csvgateway/vendors/csvgateway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/csvgateway-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://csvgateway.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://csvgateway.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.csvgateway.app/
- group: auth
  href: https://artifacts.apis.io/csvgateway/security/csvgateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/csvgateway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://csvgateway.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://csvgateway.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://csvgateway.app/register
- group: company
  title: ''
  type: Blog
  url: https://csvgateway.app/blog
- group: operate
  title: ''
  type: Support
  url: https://csvgateway.app/help
- group: commercial
  href: https://artifacts.apis.io/csvgateway/terms/csvgateway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/csvgateway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/csvgateway/privacy/csvgateway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/csvgateway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/csvgateway/eligibility/csvgateway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/csvgateway-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/csvgateway/data-license/csvgateway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/csvgateway-data-license.yml
coverage:
  checked: '2026-10-16'
  detail: The provider's site returns HTML pages for typical spec URLs (e.g., /openapi.json) without a machine‑readable OpenAPI document.
  evidence:
  - status: 200
    url: https://csvgateway.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-16'
description: CSV Gateway provides an instant CSV to REST API generation service. Users upload CSV, Excel, or JSON files and receive production‑ready API endpoints with full CRUD, filtering, authentication, and OpenAPI docs. The platform offers a free forever plan, secure hosting, analytics, and a no‑code interface to modernize data quickly.
image: https://csvgateway.app/csv_gateway_logo_main.png
layout: provider
modified: '2026-10-16'
name: CSV Gateway
nav: Providers
network: true
overview: 'CSV Gateway is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Integration, No-Code, API Generation, CSV, and REST.


  CSV Gateway''s developer surface includes documentation, pricing, signup flow, engineering blog, support, and 12 more developer resources.'
plans:
- name: CSV Gateway Plans Pricing
  plan_count: 4
  slug: csvgateway-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 16.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/csvgateway/csvgateway-2026-11-03T125728.png
security:
- kind: domain-security
  name: CSV Gateway Domain Security
  slug: csvgateway-domain-security
  summary_line: TLSv1.3 · DMARC
slug: csvgateway
tags:
- Data Integration
- No-Code
- API Generation
- CSV
- REST
- Software-as-a-Service
website: https://csvgateway.app/
---
