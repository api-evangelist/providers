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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for DaySmart Vet platform as described on the documentation site.
  name: DaySmart Vet API
  slug: daysmart-vet-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/daysmart-vet/well-known/daysmart-vet-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/daysmart-vet-status-security.txt
- group: agent
  href: https://artifacts.apis.io/daysmart-vet/llms/daysmart-vet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daysmart-vet-llms.txt
- group: auth
  href: https://artifacts.apis.io/daysmart-vet/well-known/daysmart-vet-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/daysmart-vet-security-security.txt
- group: agent
  href: https://artifacts.apis.io/daysmart-vet/well-known/daysmart-vet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daysmart-vet-well-known.yml
- group: other
  href: https://artifacts.apis.io/daysmart-vet/hosts/daysmart-vet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daysmart-vet-hosts.yml
- group: other
  href: https://artifacts.apis.io/daysmart-vet/vendors/daysmart-vet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daysmart-vet-vendors.yml
- group: build
  href: https://artifacts.apis.io/daysmart-vet/packages/daysmart-vet-packages.yml
  title: ''
  type: SDKs
  url: packages/daysmart-vet-packages.yml
- group: build
  href: https://artifacts.apis.io/daysmart-vet/packages/daysmart-vet-packages.yml
  title: ''
  type: Packages
  url: packages/daysmart-vet-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.daysmart.com/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.daysmart.com/
- group: start
  title: ''
  type: Login
  url: https://security.daysmart.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DaySmart
- group: auth
  href: https://artifacts.apis.io/daysmart-vet/security/daysmart-vet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daysmart-vet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daysmart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.daysmart.com/vet/
- group: docs
  title: ''
  type: APIReference
  url: https://sandbox.vettersoftware.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.daysmart.com/vet/demo/
- group: operate
  title: ''
  type: Support
  url: https://www.daysmart.com/vet/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.daysmart.com/vet/resources/category/blogs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.daysmart.com/vet/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.daysmart.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.daysmart.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/daysmart-vet/privacy/daysmart-vet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daysmart-vet-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation at https://sandbox.vettersoftware.com/docs/ provides HTML only and no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://sandbox.vettersoftware.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: DaySmart Vet provides cloud-based veterinary practice management software that streamlines scheduling, medical records, billing, client communication, and inventory management. The platform integrates AI tools, supports multi-location clinics, and offers extensive integrations for labs, pharmacies, and payment processors, helping veterinary practices improve efficiency and patient care.
image: https://www.daysmart.com/wp-content/uploads/2026/09/daysmart-homepage-og.png?wsr
layout: provider
modified: '2026-10-28'
name: DaySmart Vet
nav: Providers
network: true
overview: 'DaySmart Vet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Software, Cloud, and Practice Management.


  DaySmart Vet''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: DaySmart Vet Plans Pricing
  plan_count: 0
  slug: daysmart-vet-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 23.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/daysmart-vet/daysmart-vet-2026-11-03T130336.png
security:
- kind: domain-security
  name: DaySmart Vet Domain Security
  slug: daysmart-vet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: daysmart-vet
tags:
- Company
- Veterinary
- Software
- Cloud
- Practice Management
website: https://daysmart.com/
---
