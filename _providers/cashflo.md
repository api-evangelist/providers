---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://developer.cashflo.io
  baseurl_source: declared
  description: The Ingest API from CashFlo — 3 operation(s) for ingest.
  name: CashFlo Ingest API
  slug: cashflo-ingest-api
artifact_total: 7
collections:
- collection_type: open
  name: Cashflo Data Ingestion API Documentation Ingest API
  slug: open-cashflo-ingest-api
common:
- group: other
  href: https://artifacts.apis.io/cashflo/capabilities/cashflo-capability-edges.yml
  title: CashFlo Business Capability Map
  type: CapabilityMap
  url: capabilities/cashflo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.cashflo.io/
- group: agent
  href: https://artifacts.apis.io/cashflo/skills/cashflo-ingest-grns.md
  title: ''
  type: AgentSkill
  url: skills/cashflo-ingest-grns.md
- group: agent
  href: https://artifacts.apis.io/cashflo/mcp/cashflo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cashflo-mcp.yml
- group: other
  href: https://artifacts.apis.io/cashflo/overlays/cashflo-data-ingestion-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cashflo-data-ingestion-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cashflo.io
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cashflo.io
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cashflo.io
- group: auth
  href: https://artifacts.apis.io/cashflo/authentication/cashflo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cashflo-authentication.yml
- group: design
  href: https://artifacts.apis.io/cashflo/conventions/cashflo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cashflo-conventions.yml
- group: design
  href: https://artifacts.apis.io/cashflo/conformance/cashflo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cashflo-conformance.yml
- group: design
  href: https://artifacts.apis.io/cashflo/lifecycle/cashflo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cashflo-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cashflo/security/cashflo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashflo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cashflo/llms/cashflo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cashflo-llms.txt
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cashflo.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cashflo
- group: company
  title: ''
  type: Blog
  url: https://www.cashflo.io/magazine
- group: start
  title: ''
  type: Login
  url: https://app.cashflo.io/#/account/login
- group: operate
  title: ''
  type: Support
  url: https://www.cashflo.io/talk-to-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cashflo.io/tnc/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cashflo.io/tnc/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cashflo/terms/cashflo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cashflo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cashflo/privacy/cashflo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cashflo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cashflo/compliance/cashflo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cashflo-compliance.yml
- group: other
  href: https://artifacts.apis.io/cashflo/eligibility/cashflo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cashflo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cashflo/ai-preferences/cashflo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cashflo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cashflo/data-license/cashflo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cashflo-data-license.yml
created: '2026-07-17'
description: CashFlo is an India-based fintech platform that automates enterprise finance operations across accounts payable, payments, GST compliance, vendor management, and supply-chain financing. Its modules cover invoice OCR and n-way matching, approval workflows, multi-bank payments and reconciliation, GST filing / e-invoicing / e-way bills, vendor onboarding and KYC, and dynamic cash discounting for working-capital optimization. CashFlo connects to major ERPs (SAP ECC/S4 HANA/Business One, Oracle NetSuite/Fusion/EBS, Microsoft Dynamics 365/NAV/Business Central) and exposes a JWT-secured Data Ingestion API for pushing purchase orders and goods-receipt notes into the platform. Backed by General Catalyst.
image: https://cdn.prod.website-files.com/649d312d8aeae2926e7af2fe/674acdb7d5b408c0e8e9cf34_Homepage.webp
layout: provider
modified: '2026-07-18'
name: CashFlo
nav: Providers
network: true
overview: 'CashFlo publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Ingest API. Tagged areas include Company, Fintech, Accounts Payable, Payments, and Working Capital.


  The CashFlo catalog on APIs.io includes 1 Spectral governance ruleset.


  CashFlo''s developer surface includes documentation, API reference, authentication, engineering blog, support, and 22 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: CashFlo API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: cashflo-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.29
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 41.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cashflo/cashflo-2026-07-25T204721.png
security:
- kind: authentication
  name: CashFlo Authentication
  slug: cashflo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CashFlo Domain Security
  slug: cashflo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Ingest goods-receipt notes (GRNs) into CashFlo
  slug: cashflo-ingest-grns
  url: https://artifacts.apis.io/cashflo/skills/cashflo-ingest-grns.md
- name: Ingest purchase orders into CashFlo and reconcile errors
  slug: cashflo-ingest-purchase-orders
  url: https://artifacts.apis.io/cashflo/skills/cashflo-ingest-purchase-orders.md
slug: cashflo
tags:
- Company
- Fintech
- Accounts Payable
- Payments
- Working Capital
- Supply Chain Finance
- ERP Integration
- Compliance
- India
website: https://www.cashflo.io/
---
