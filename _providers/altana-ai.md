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
  url: https://altana.ai
- group: other
  title: ''
  type: Platform
  url: https://altana.ai/platform
- group: company
  title: ''
  type: Blog
  url: https://altana.ai/resources
- group: start
  title: ''
  type: SignUp
  url: https://altana.ai/request-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altana.ai/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altana.ai/legal
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.altana.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.altana.ai/
- group: agent
  href: https://artifacts.apis.io/altana-ai/llms/altana-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altana-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/altana-ai/well-known/altana-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altana-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/altana-ai/security/altana-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altana-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/altana-ai/security/altana-ai-trust-center.yml
  title: Altana Trust Center (artifact)
  type: TrustCenter
  url: security/altana-ai-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/altana-ai/terms/altana-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altana-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altana-ai/privacy/altana-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altana-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altana-ai/compliance/altana-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/altana-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/altana-ai/eligibility/altana-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altana-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/altana-ai/ai-preferences/altana-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/altana-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/altana-ai/data-license/altana-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altana-ai-data-license.yml
created: '2026-07-17'
description: Altana is an AI-powered network for trusted trade, operating the world's largest knowledge graph of the global supply chain — a map covering roughly half of global trade and 600M+ companies, built from shipment and product information contributed by logistics providers and businesses. Altana connects enterprises, logistics providers, suppliers, and government agencies (including US Customs and Border Protection) around a shared source of product truth, delivered as Product Passports and the Atlas knowledge graph. Its solutions span trade and tariffs, sourcing and procurement, supplier management and screening, supply chain risk, regulatory compliance (UFLPA, EUDR, Section 889), and trade compliance. The Atlas Graph API (customer-provisioned, HMAC-signed API keys) exposes advanced searches across the Atlas knowledge graph, including notebook-based analysis in Databricks.
image: https://cdn.sanity.io/images/izvqcpbx/production/5b4cdb616cf439133ed92cc4800df234d362f339-1200x600.png
layout: provider
modified: '2026-07-17'
name: Altana AI
nav: Providers
network: true
overview: 'Altana AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Supply Chain, Trade Compliance, and Supply Chain Intelligence.


  Altana AI''s developer surface includes engineering blog, signup flow, and 16 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 13.3
      score: 15.3
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.22
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/altana-ai/altana-ai-2026-07-25T195831.png
security:
- kind: domain-security
  name: Altana AI Domain Security
  slug: altana-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Altana AI Trust Center
  slug: altana-ai-trust-center
  summary_line: FedRAMP High, SOC 2, ISO/IEC 27001, IRAP, IC C2E, ACSC Essential Eight, Cyber Essentials, Cyber Essentials Plus
slug: altana-ai
tags:
- Company
- Artificial Intelligence
- Supply Chain
- Trade Compliance
- Supply Chain Intelligence
- Knowledge Graph
- Risk Management
- Government
- Sourcing And Procurement
- Value Chain
website: https://altana.ai
---
