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
- description: API for CorneaGen services (no public documentation found)
  name: CorneaGen API
  slug: corneagen-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/corneagen/hosts/corneagen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corneagen-hosts.yml
- group: other
  href: https://artifacts.apis.io/corneagen/vendors/corneagen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corneagen-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corneagen.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corneagen.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CorneaGen
- group: auth
  href: https://artifacts.apis.io/corneagen/security/corneagen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corneagen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corneagen.com/
- group: commercial
  href: https://artifacts.apis.io/corneagen/terms/corneagen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corneagen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corneagen/privacy/corneagen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corneagen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corneagen/eligibility/corneagen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corneagen-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/corneagen/data-license/corneagen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corneagen-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec found on api.corneagen.com or corneagen.com.
  evidence:
  - status: 404
    url: https://api.corneagen.com/openapi.json
  - status: 403
    url: https://corneagen.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: CorneaGen provides a comprehensive surgeon portal offering corneal tissue services, products, and educational resources. The platform enables eye surgeons to request tissue, access product information, view reimbursement details, and engage with training materials. It also includes regulatory information, adverse reaction reporting, and a range of corneal surgical solutions such as DSAEK, DMEK, and pre‑loaded grafts, supporting ophthalmic professionals worldwide.
layout: provider
modified: '2026-10-11'
name: CorneaGen
nav: Providers
network: true
overview: CorneaGen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Ophthalmology, Surgery, and Tissue.
random_paper: 26
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corneagen/corneagen-2026-11-03T125337.png
security:
- kind: domain-security
  name: CorneaGen Domain Security
  slug: corneagen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corneagen
tags:
- Company
- Healthcare
- Ophthalmology
- Surgery
- Tissue
website: https://corneagen.com/
---
