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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Re-Leased provides a robust API for property management, lease management, operations, and accounting integrations.
  name: Re-Leased API
  slug: re-leased-api-2
- description: 'Re-Leased API as documented publicly: 64 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Re-Leased API
  slug: re-leased-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/re-leased/rules/re-leased-rules.yml
  title: ''
  type: Spectral
  url: rules/re-leased-rules.yml
- group: design
  href: https://artifacts.apis.io/re-leased/json-ld/re-leased-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/re-leased-context.jsonld
- group: design
  href: https://artifacts.apis.io/re-leased/vocabulary/re-leased-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/re-leased-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/re-leased/data-model/re-leased-data-model.yml
  title: ''
  type: DataModel
  url: data-model/re-leased-data-model.yml
- group: design
  href: https://artifacts.apis.io/re-leased/conformance/re-leased-conformance.yml
  title: ''
  type: Conformance
  url: conformance/re-leased-conformance.yml
- group: auth
  href: https://artifacts.apis.io/re-leased/well-known/re-leased-signin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/re-leased-signin-security.txt
- group: auth
  href: https://artifacts.apis.io/re-leased/well-known/re-leased-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/re-leased-portal-security.txt
- group: auth
  href: https://artifacts.apis.io/re-leased/well-known/re-leased-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/re-leased-help-security.txt
- group: auth
  href: https://artifacts.apis.io/re-leased/well-known/re-leased-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/re-leased-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/re-leased/well-known/re-leased-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/re-leased-api-security.txt
- group: agent
  href: https://artifacts.apis.io/re-leased/well-known/re-leased-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/re-leased-well-known.yml
- group: other
  href: https://artifacts.apis.io/re-leased/hosts/re-leased-hosts.yml
  title: ''
  type: Hosts
  url: hosts/re-leased-hosts.yml
- group: other
  href: https://artifacts.apis.io/re-leased/vendors/re-leased-vendors.yml
  title: ''
  type: Vendors
  url: vendors/re-leased-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: http://trust.re-leased.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.re-leased.com/
- group: auth
  title: ''
  type: Security
  url: https://www.re-leased.com/product/security
- group: docs
  title: ''
  type: APIReference
  url: https://api.re-leased.com/swagger/ui/index
- group: auth
  href: https://artifacts.apis.io/re-leased/security/re-leased-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/re-leased-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.re-leased.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.re-leased.com/product/apis
- group: commercial
  title: ''
  type: Pricing
  url: https://www.re-leased.com/en-us/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.re-leased.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.re-leased.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.re-leased.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.re-leased.com/resources/support
coverage:
  checked: '2026-11-09'
  detail: The API documentation page is HTML with no machine‑readable OpenAPI/GraphQL spec linked.
  evidence:
  - status: 200
    url: https://www.re-leased.com/product/apis
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Re-Leased provides comprehensive commercial property management software for owners, investors, and property management companies. Their platform offers lease management, property operations, maintenance, arrears and credit control, budgeting, reporting, and integrated accounting. Targeting multifamily, office, retail, industrial, government, and nonprofit sectors, Re-Leased delivers SaaS solutions that streamline real‑estate portfolio management, tenant portals, and AI‑driven analytics, supporting large and local portfolios worldwide.
image: https://www.re-leased.com/hubfs/Screenshot%202025-03-21%20at%202.42.57%20PM.png
json_schemas:
- name: GetApiAccountsResponse
  property_count: 4
  slug: re-leased-get-api-accounts-response
- name: GetApiContactsResponse
  property_count: 4
  slug: re-leased-get-api-contacts-response
- name: GetApiCreditNotesIdResponse
  property_count: 4
  slug: re-leased-get-api-credit-notes-id-response
- name: GetApiDisbursementProfilesResponse
  property_count: 4
  slug: re-leased-get-api-disbursement-profiles-response
- name: GetApiInsurancePoliciesIdAttachmentsAttachmentidDownloadResp
  property_count: 5
  slug: re-leased-get-api-insurance-policies-id-attachments-attachmentid-download-resp
- name: GetApiInvoicesIdResponse
  property_count: 4
  slug: re-leased-get-api-invoices-id-response
jsonld:
- class_count: 7
  name: Re Leased Context
  property_count: 0
  slug: re-leased-context
layout: provider
modified: '2026-11-09'
name: Re-Leased
nav: Providers
network: true
overview: 'Re-Leased is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Property Management, Software-as-a-Service, Commercial Software, and Re-Leased.


  The Re-Leased catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Re-Leased''s developer surface includes API reference, documentation, pricing, engineering blog, support, and 20 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Re-Leased API Rules
  rule_count: 35
  severity_counts:
    error: 30
    hint: 0
    info: 3
    warn: 2
  slug: re-leased-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 30.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 26.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Re-Leased Domain Security
  slug: re-leased-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: re-leased
tags:
- Real Estate
- Property Management
- Software-as-a-Service
- Commercial Software
- Re-Leased
website: https://www.re-leased.com/
---
