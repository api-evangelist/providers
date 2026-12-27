---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
api_count: 5
apis:
- description: 'Franchise Sales / Development module (path segment "fs"). Import and export franchise development leads, prospects, and the franchise sales pipeline used to recruit and qualify new franchisees. Exact '
  name: FranConnect Franchise Sales API
  slug: franconnect-franchise-sales-api
- description: CRM module (path segment "cm"). Read and write contacts and relationship/communication records that support franchise and consumer engagement. Endpoint paths are modeled from the published module stru
  name: FranConnect CRM API
  slug: franconnect-crm-api
- description: Info Manager module (path segment "fim"). The system of record for franchisee and unit/location profiles, plus document retrieval - recent releases added dedicated REST endpoints for programmatic acce
  name: FranConnect Info Manager API
  slug: franconnect-info-manager-api
- description: Finance module (path segment "manage-finance"). Import and export financial data - unit sales reporting, royalties, fees, and invoicing used to calculate and reconcile franchisee obligations. Endpoint
  name: FranConnect Finance API
  slug: franconnect-finance-api
- description: Admin module (path segment "admin"). Administrative entities such as users, roles, and configuration that govern the FranConnect Sky tenant. Endpoint paths are modeled from the published module struct
  name: FranConnect Admin API
  slug: franconnect-admin-api
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.franconnect.com/feed/
- group: auth
  href: https://artifacts.apis.io/franconnect/security/franconnect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/franconnect-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/franconnect/security/franconnect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/franconnect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/franconnect/security/franconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/franconnect-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/franconnect
- group: company
  title: ''
  type: Website
  url: https://www.franconnect.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.franconnect.net/
- group: docs
  title: ''
  type: Documentation
  url: https://marketplace.franconnect.net/api-detail.html
- group: commercial
  href: https://artifacts.apis.io/franconnect/plans/franconnect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/franconnect-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/franconnect/compliance/franconnect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/franconnect-compliance.yml
created: '2026-07-04'
description: FranConnect is a franchise and multi-location management platform used by 1,500+ brands across roughly one million locations, covering franchise development and sales, franchisee/unit information management, field operations and audits, financials and royalties, and CRM. Its FranConnect Sky product exposes a RESTful API - organized by module (Franchise Sales "fs", CRM "cm", Info Manager "fim", Finance "manage-finance", and Admin "admin") - that lets customers import and export data between FranConnect Sky and third-party applications. All API calls are made over HTTPS and authenticated with an Authorization-Token header. API access is not open/self-serve - it is gated behind a FranConnect Sky customer or partner account, with credentials provisioned by FranConnect, and the reference documentation portal (docs.franconnect.net) requires a signed-in account.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/franconnect.png
layout: provider
modified: '2026-10-06'
name: FranConnect
nav: Providers
network: true
overview: 'FranConnect is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Franchise Management, Franchise Development, Field Operations, Multi-Location, and CRM.


  FranConnect''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: FranConnect Plans Pricing
  plan_count: 1
  slug: franconnect-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 15.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 78.6
    operational_transparency: 9.5
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/franconnect/franconnect-2026-07-25T215117.png
security:
- kind: domain-security
  name: FranConnect Domain Security
  slug: franconnect-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FranConnect Vulnerability Disclosure
  slug: franconnect-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: FranConnect Trust Center
  slug: franconnect-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: franconnect
tags:
- Franchise Management
- Franchise Development
- Field Operations
- Multi-Location
- CRM
- Franchise Sales
- Software-as-a-Service
website: https://www.franconnect.com/en/
---
