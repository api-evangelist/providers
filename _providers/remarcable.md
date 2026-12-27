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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.remarcable.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.remarcable.com/
- group: start
  title: ''
  type: Login
  url: https://app.remarcable.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.remarcable.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.remarcable.com/support-center
- group: company
  title: ''
  type: Blog
  url: https://www.remarcable.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remarcable.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remarcable.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://www.remarcable.com/integration
- group: agent
  href: https://artifacts.apis.io/remarcable/llms/remarcable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remarcable-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.remarcable.com/blog/soc-2-compliance
- group: auth
  href: https://artifacts.apis.io/remarcable/security/remarcable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/remarcable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/remarcable/security/remarcable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remarcable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/remarcable/terms/remarcable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remarcable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remarcable/privacy/remarcable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remarcable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/remarcable/eligibility/remarcable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/remarcable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/remarcable/ai-preferences/remarcable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/remarcable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/remarcable/data-license/remarcable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/remarcable-data-license.yml
created: '2026-07-17'
description: Remarcable is an AI-powered procurement and materials-management platform built for MEP (mechanical, electrical, plumbing) trade contractors, distributors, and construction teams. It unifies purchasing, purchase-order and invoice processing, inventory and warehouse visibility, prefabrication workflows, and tool/equipment crib management into a single system, with AI-assisted smart search, document OCR, field note-to-order conversion, and invoice verification. Remarcable connects to accounting and ERP systems (QuickBooks Desktop and Online, Sage 50/100/300, Acumatica, Viewpoint Spectrum/Vista, Foundation, Procore, and more) plus supplier catalogs to automate data entry and reduce errors. The company reports 30,000+ active users and over $900M in monthly material purchases processed, is SOC 2 certified, and raised a $15M Series A led by Insight Partners. Remarcable does not currently publish a public developer API or SDK program; its integration surface is delivered through pre-built
  ERP and supplier connectors.
image: https://cdn.prod.website-files.com/6671029230513cc84f617773/6a472ca392034523692a6f17_site-logo.png
layout: provider
modified: '2026-07-21'
name: Remarcable
nav: Providers
network: true
overview: 'Remarcable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Procurement, Materials Management, and Supply Chain.


  Remarcable''s developer surface includes signup flow, pricing, support, engineering blog, and 14 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remarcable/remarcable-2026-09-02T153327.png
security:
- kind: domain-security
  name: Remarcable Domain Security
  slug: remarcable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Remarcable Trust Center
  slug: remarcable-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type II
slug: remarcable
tags:
- Company
- Construction
- Procurement
- Materials Management
- Supply Chain
- Electrical Contractors
- MEP
- Inventory
- ERP Integration
- Prefabrication
- Tool Management
- Construction Technology
website: https://www.remarcable.com/
---
