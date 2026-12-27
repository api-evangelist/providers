---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 4
apis:
- description: Modeled loan-file exchange surface - create, read, and update mortgage loan files, submit loan data to lenders/investors, and import/export loan data (LendingPad describes MISMO-style 3.2/3.4 loan-dat
  name: LendingPad Loans API (modeled)
  provenance: modeled
  slug: lendingpad-loans-api
- description: Modeled document and condition exchange surface - push borrower and loan documents into the LendingPad LOS (as POS/doc-prep partners like Floify and DocMagic do) and manage underwriting conditions and
  name: LendingPad Documents & Conditions API (modeled)
  provenance: modeled
  slug: lendingpad-documents-conditions-api
- description: Modeled product, pricing, and eligibility (PPE) exchange surface - integrations with pricing engines such as Polly, Lender Price, Optimal Blue, and LoanNex return real-time product and pricing results
  name: LendingPad Pricing & Product Eligibility API (modeled)
  provenance: modeled
  slug: lendingpad-pricing-eligibility-api
- description: Modeled event/notification surface - partner integrations describe synchronization of field updates, critical dates, and loan-status changes back to external systems (e.g. Shape's bi-directional sync)
  name: LendingPad Webhooks & Events (modeled)
  provenance: modeled
  slug: lendingpad-webhooks-events-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/lendingpad/security/lendingpad-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lendingpad-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lendingpad/security/lendingpad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendingpad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lendingpad.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lendingpad
- group: docs
  title: ''
  type: Documentation
  url: https://lendingpad.com/api-terms
- group: company
  title: ''
  type: PartnerProgram
  url: https://lendingpad.com/partners-marketplace
- group: other
  title: ''
  type: KnowledgeBase
  url: https://kb.lendingpad.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://blog.lendingpad.com
- group: commercial
  href: https://artifacts.apis.io/lendingpad/plans/lendingpad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lendingpad-plans-pricing.yml
created: '2026-07-04'
description: LendingPad is a cloud-based mortgage loan origination system (LOS) that lets brokers, lenders, and institutions originate, process, underwrite, close, and fund residential mortgage loans with real-time, multi-user collaboration across the borrower, broker, lender, and service-provider lifecycle. It ships in Broker, Lender, Processing, and Institution editions and runs a large Partners Marketplace of integrated vendors (credit, AUS, AVM/appraisal, title, compliance, doc-prep, pricing/PPE, POS, CRM, and investors such as Fannie Mae, Freddie Mac, UWM, and Rocket Mortgage). LendingPad exposes an Enterprise API for loan data exchange, but access is gated - it is limited to Lender Edition clients under an executed API Agreement and NDA, keys and testing-site access are issued by the support desk, and there is no public developer portal or self-serve API reference. The API entries below are honestly modeled from the vendor-integration and marketplace capabilities LendingPad describes
  publicly; endpoint-level surfaces are not published and are not fabricated here.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lendingpad.png
layout: provider
modified: '2026-07-04'
name: LendingPad
nav: Providers
network: true
overview: 'LendingPad is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Mortgage, Loan Origination System, LOS, Lending, and Fintech.


  LendingPad''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: LendingPad Plans Pricing
  plan_count: 4
  slug: lendingpad-plans-pricing
random_paper: 6
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 11.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.23
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lendingpad/lendingpad-2026-07-25T224859.png
security:
- kind: domain-security
  name: LendingPad Domain Security
  slug: lendingpad-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: LendingPad Trust Center
  slug: lendingpad-trust-center
  summary_line: SOC 2
slug: lendingpad
tags:
- Mortgage
- Loan Origination System
- LOS
- Lending
- Fintech
- Financial Services
- Real Estate
- Partner API
- Gated API
website: https://lendingpad.com
---
