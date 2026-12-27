---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Modeled matter and contact/client management surface that third-party Marketplace apps integrate against - matters (number, title, practice area, status, responsible attorney), contacts/clients (indiv
  name: LEAP Matters & Contacts API
  provenance: modeled
  slug: leap-matters-contacts-api
- description: Modeled time recording, invoicing, and billing surface, evidenced by LEAP's own marketed "automatic timekeeping" and "multiple billing and payment options" features and by production Marketplace integ
  name: LEAP Time & Billing API
  provenance: modeled
  slug: leap-time-billing-api
- description: Modeled trust ledger surface (receipts, disbursements, transfers, balances) reflecting LEAP's marketed legal/trust accounting functionality, a core, heavily regulated feature of the practice managemen
  name: LEAP Trust Accounting API
  provenance: modeled
  slug: leap-trust-accounting-api
- description: Modeled document metadata and automation surface - LEAP's core "automated legal documents" and court-form assembly capability, tightly coupled to Microsoft 365. Marketplace developers demonstrate docu
  name: LEAP Documents API
  provenance: modeled
  slug: leap-documents-api
- description: Modeled calendar/diary and appointment-scheduling surface, evidenced by production Marketplace scheduling integrations (e.g. LawTap) and Microsoft 365 calendar integration. No public endpoint list, ba
  name: LEAP Calendar API
  provenance: modeled
  slug: leap-calendar-api
- description: LEAP Legal Software API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: LEAP Legal Software API
  slug: leap-legal-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/leap-legal/rules/leap-legal-rules.yml
  title: ''
  type: Spectral
  url: rules/leap-legal-rules.yml
- group: design
  href: https://artifacts.apis.io/leap-legal/json-ld/leap-legal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leap-legal-context.jsonld
- group: design
  href: https://artifacts.apis.io/leap-legal/vocabulary/leap-legal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leap-legal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leap-legal/data-model/leap-legal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leap-legal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/leap-legal/authentication/leap-legal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leap-legal-authentication.yml
- group: design
  href: https://artifacts.apis.io/leap-legal/conformance/leap-legal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leap-legal-conformance.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leaplegalsoftware.com/
- group: auth
  href: https://artifacts.apis.io/leap-legal/security/leap-legal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leap-legal-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/leap-legal/well-known/leap-legal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leap-legal-well-known.yml
- group: other
  href: https://artifacts.apis.io/leap-legal/hosts/leap-legal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leap-legal-hosts.yml
- group: other
  href: https://artifacts.apis.io/leap-legal/vendors/leap-legal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leap-legal-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.leap.build/api-reference/Getting-Started
- group: auth
  href: https://artifacts.apis.io/leap-legal/security/leap-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leap-legal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leaplegalsoftware.com/us/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.leap.build/
- group: commercial
  href: https://artifacts.apis.io/leap-legal/plans/leap-legal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leap-legal-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://leaplegalsoftware.com/us/blog/
coverage:
  checked: '2026-12-09'
  detail: API documentation requires partner registration and app review, no public endpoints disclosed.
  evidence:
  - status: 200
    url: https://developer.leap.build/
  reason: partner-login
  state: gated
created: '2026-07-04'
description: LEAP Legal Software provides a cloud‑based, all‑in‑one legal practice management platform that combines case management, document automation, legal accounting, trust accounting, billing, time‑keeping, online payments and AI‑driven insights. Designed for law firms of all sizes, LEAP integrates tightly with Microsoft 365 and offers mobile apps for iOS and Android, as well as a web interface. The platform is hosted on Amazon Web Services, is SOC 2 certified, and supports secure data transmission and storage. While LEAP offers a Developer Console and Marketplace for approved third‑party integrations, the detailed API specifications, base URLs and authentication mechanisms are gated behind partner registration and app review, and no public OpenAPI document is available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leap-legal.png
json_schemas:
- name: GetApiV3MattersResponse
  property_count: 2
  slug: leap-legal-get-api-v3-matters-response
jsonld:
- class_count: 1
  name: Leap Legal Context
  property_count: 2
  slug: leap-legal-context
layout: provider
modified: '2026-07-04'
name: LEAP Legal Software
nav: Providers
network: true
overview: 'LEAP Legal Software is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, Legal Tech, Practice Management, Legal Accounting, and Trust Accounting.


  The LEAP Legal Software catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LEAP Legal Software''s developer surface includes authentication, getting-started guide, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: LEAP Legal Software Plans Pricing
  plan_count: 2
  slug: leap-legal-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: LEAP Legal Software API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: leap-legal-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 22.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 25.6
    discoverability: 62.5
    operational_transparency: 14.3
  previous_composite: 23.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leap-legal/leap-legal-2026-07-25T224746.png
security:
- kind: authentication
  name: LEAP Legal Software Authentication
  slug: leap-legal-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LEAP Legal Software Domain Security
  slug: leap-legal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LEAP Legal Software Trust Center
  slug: leap-legal-trust-center
  summary_line: trust center published
slug: leap-legal
tags:
- Legal
- Legal Tech
- Practice Management
- Legal Accounting
- Trust Accounting
- Document Automation
website: https://www.leaplegalsoftware.com/us/
---
