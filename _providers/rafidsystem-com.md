---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 311
  human_in_the_loop: 13
  name: Rafid System Agentic Access
  operation_count: 363
  slug: rafidsystem-com-agentic-access
  summary_line: 363 operations · 311 acting · 13 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: 'The calling Rafid API key''s billing account: prepaid credit balance, subscription allowance, usage and ledger transactions.'
  name: Rafid System Account API
  slug: rafidsystem-com-account-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: Public discovery, pricing and tool-catalog endpoints for AI agents and agent marketplaces.
  name: Rafid System Agent API
  slug: rafidsystem-com-agent-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: 'vehicle_value_estimate ($0.25): global, deterministic fair-market valuation of a passenger vehicle from comparable-market evidence — valuation range (low/mid/high), private-sale, dealer buy (trade-in)'
  name: Rafid System Automotive API
  slug: rafidsystem-com-automotive-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: The Distribution API from Rafid System — 1 operation(s) for distribution.
  name: Rafid System Distribution API
  slug: rafidsystem-com-distribution-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: 'document_facts_extract ($0.25): converts business documents from any country (contracts, invoices, purchase orders, quotations, tenders/RFPs, leases, policies, financial reports, legal documents, CVs,'
  name: Rafid System Document Intelligence API
  slug: rafidsystem-com-document-intelligence-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: 'invoice_anomaly_check ($0.25): deterministic pre-payment invoice anomaly detection for accounts-payable agents in any country — arithmetic (quantity × unit price, subtotal, tax, total, decimal-safe wi'
  name: Rafid System Finance API
  slug: rafidsystem-com-finance-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: 'Rafid Agent Intelligence: company research, discovery and evidence-tiered risk signals from public web sources. Inert (no external calls) until an operator configures the relevant provider — see GET /'
  name: Rafid System Intelligence API
  slug: rafidsystem-com-intelligence-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: Pay-per-call over the Bitcoin Lightning Network via the L402 protocol (macaroon + BOLT11 invoice); no account or API key. Payment-gated endpoints exist only when L402_ENABLED=true.
  name: Rafid System L402 API
  slug: rafidsystem-com-l402-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: Annual maintenance reserve estimation.
  name: Rafid System Maintenance API
  slug: rafidsystem-com-maintenance-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: 'Machine Payments Protocol (HTTP ''Payment'' auth scheme, https://mpp.dev): one-time charges per call and budgeted, metered sessions over Tempo payment channels; no account or API key. Payment-gated endp'
  name: Rafid System MPP API
  slug: rafidsystem-com-mpp-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: Oman/Muscat-specific property analysis using local rental/sale comparables, normalization, confidence scoring and provenance. Muscat governorate only; see GET /llms.txt for supported areas and data li
  name: Rafid System Oman API
  slug: rafidsystem-com-oman-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: 'Free Preview: POST /api/v1/preview/{capability} checks whether a paid capability has useful data/analysis available for a given input, at no cost and with no account — evidence that the paid call is w'
  name: Rafid System Preview API
  slug: rafidsystem-com-preview-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: 'Procurement supplier screening for AI procurement agents: oman_supplier_check screens an Oman supplier (identity, activity, website/contact/address consistency, sanctions and public-risk indicators) b'
  name: Rafid System Procurement API
  slug: rafidsystem-com-procurement-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: Property analysis and comparison calculations.
  name: Rafid System Property API
  slug: rafidsystem-com-property-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: 'Global, evidence-first company risk intelligence for AI agents: company_reputation_check investigates a company in any country (registry identity, sanctions-list name screening, adverse media with leg'
  name: Rafid System Risk Intelligence API
  slug: rafidsystem-com-risk-intelligence-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: Public discovery, health and documentation endpoints.
  name: Rafid System System API
  slug: rafidsystem-com-system-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: Asynchronous AI telephone calls with explicit safety, provider and completion-state boundaries.
  name: Rafid System Voice API
  slug: rafidsystem-com-voice-api
- baseURL: https://api.rafidsystem.com
  baseurl_source: declared
  description: Pay-per-call protocol information, always available; payment-gated endpoints are settled on-chain via the x402 protocol and require no account or API key.
  name: Rafid System X402 API
  slug: rafidsystem-com-x402-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/rafidsystem-com/capabilities/rafidsystem-com-capability-edges.yml
  title: Rafid System Business Capability Map
  type: CapabilityMap
  url: capabilities/rafidsystem-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rafidsystem-com/agentic-access/rafidsystem-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rafidsystem-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rafidsystem-com/plans/rafidsystem-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rafidsystem-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rafidsystem-com/rules/rafidsystem-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rafidsystem-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rafidsystem-com/vocabulary/rafidsystem-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rafidsystem-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rafidsystem-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rafidsystem-com/conventions/rafidsystem-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rafidsystem-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/rafidsystem-com/conventions/rafidsystem-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rafidsystem-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rafidsystem-com/authentication/rafidsystem-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rafidsystem-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rafidsystem-com/errors/rafidsystem-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rafidsystem-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rafidsystem-com/conformance/rafidsystem-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rafidsystem-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rafidsystem-com/llms/rafidsystem-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rafidsystem-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rafidsystem-com/a2a/rafidsystem-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rafidsystem-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rafidsystem-com/well-known/rafidsystem-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rafidsystem-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rafidsystem-com/hosts/rafidsystem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rafidsystem-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rafidsystem-com/vendors/rafidsystem-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rafidsystem-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rafidsystem.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.rafidsystem.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rafidsystem.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.rafidsystem.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.rafidsystem.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://api.rafidsystem.com/api/v1/discovery/intents/before_onboarding_a_supplier
- group: docs
  title: ''
  type: APIReference
  url: https://api.rafidsystem.com/docs
- group: auth
  href: https://artifacts.apis.io/rafidsystem-com/security/rafidsystem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rafidsystem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rafidsystem.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rafidsystem.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rafidsystem.com/pricing
- group: company
  title: ''
  type: About
  url: https://www.rafidsystem.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.rafidsystem.com/blog
created: '2026-11-22'
description: Rafid System is an Omani cloud‑based platform that provides comprehensive facility and property management solutions. Founded in 2023, it offers bilingual Arabic‑English interfaces, QR‑based asset tracking, GPS technician dispatch, automated SLA timers, and secure data handling with AES‑256 encryption. The service aims to reduce maintenance costs by up to 40% and boost productivity by up to 60% for real‑estate and facility operators across the Gulf region.
image: https://www.rafidsystem.com/images/og-image.png
layout: provider
modified: '2026-11-22'
name: Rafid System
nav: Providers
network: true
overview: 'Rafid System publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Agent API, Automotive API, and 15 more. Tagged areas include Company, Property Management, Facility Management, Software-as-a-Service, and Oman.


  The Rafid System catalog on APIs.io includes 1 Spectral governance ruleset.


  Rafid System''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Rafid System Plans Pricing
  plan_count: 3
  slug: rafidsystem-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Rafid System API Rules
  rule_count: 56
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 16
  slug: rafidsystem-com-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.1
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 52.6
    developer_ergonomics: 37.8
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - oman
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rafid System Authentication
  slug: rafidsystem-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rafid System Domain Security
  slug: rafidsystem-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: rafidsystem-com-fetch-agent-metadata
  slug: rafidsystem-com-fetch-agent-metadata
  url: https://artifacts.apis.io/rafidsystem-com/skills/rafidsystem-com-fetch-agent-metadata.md
- name: rafidsystem-com-invoice-anomaly-check
  slug: rafidsystem-com-invoice-anomaly-check
  url: https://artifacts.apis.io/rafidsystem-com/skills/rafidsystem-com-invoice-anomaly-check.md
- name: rafidsystem-com-mpp-use-session
  slug: rafidsystem-com-mpp-use-session
  url: https://artifacts.apis.io/rafidsystem-com/skills/rafidsystem-com-mpp-use-session.md
- name: rafidsystem-com-oman-supplier-screen
  slug: rafidsystem-com-oman-supplier-screen
  url: https://artifacts.apis.io/rafidsystem-com/skills/rafidsystem-com-oman-supplier-screen.md
- name: rafidsystem-com-risk-intelligence-assess
  slug: rafidsystem-com-risk-intelligence-assess
  url: https://artifacts.apis.io/rafidsystem-com/skills/rafidsystem-com-risk-intelligence-assess.md
slug: rafidsystem-com
tags:
- Company
- Property Management
- Facility Management
- Software-as-a-Service
- Oman
website: https://rafidsystem.com/
---
