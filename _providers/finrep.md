---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/finrep/plans/finrep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finrep-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://finrep.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finrep.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.finrep.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.finrep.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.finrep.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finrep.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finrep.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finrepai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/FinrepAI
- group: agent
  href: https://artifacts.apis.io/finrep/llms/finrep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finrep-llms.txt
- group: auth
  href: https://artifacts.apis.io/finrep/security/finrep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/finrep-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/finrep/security/finrep-trust-center.yml
  title: ''
  type: Compliance
  url: security/finrep-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/finrep/security/finrep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finrep-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/finrep/terms/finrep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finrep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finrep/privacy/finrep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finrep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finrep/compliance/finrep-compliance.yml
  title: ''
  type: Attestations
  url: compliance/finrep-compliance.yml
- group: other
  href: https://artifacts.apis.io/finrep/eligibility/finrep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finrep-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finrep/ai-preferences/finrep-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finrep-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finrep/data-license/finrep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finrep-data-license.yml
created: '2026-07-17'
description: Finrep is an AI-powered financial reporting intelligence platform for the office of the CFO. It helps SEC reporting, technical accounting, legal counsel, investor relations, disclosure committee, internal audit, tax, and ESG teams research, benchmark, validate, and draft SEC disclosures grounded in EDGAR filings, authoritative accounting guidance (ASC/IFRS), and IR materials — with every answer traceable to inspectable source documents. Finrep ships 40+ purpose-built CFO-office workflows spanning comment-letter analysis, disclosure drafting, Section 16 filing, and peer benchmarking, and can deploy on-premises or in a private cloud. Backed by Accel.
image: https://cdn.finrep.ai/assets/finrep-web/assets/images/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.finrep.ai over HTTP.
  name: Finrep MCP Server
  slug: finrep
modified: '2026-07-19'
name: Finrep
nav: Providers
network: true
overview: 'Finrep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Financial Reporting, SEC Filings, and Accounting.


  Finrep''s developer surface includes documentation, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Finrep Plans Pricing
  plan_count: 1
  slug: finrep-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 20.6
      score: 18.5
      weight: 0.15
    base: 23.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.74
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 22.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finrep/finrep-2026-07-25T214541.png
security:
- kind: domain-security
  name: Finrep Domain Security
  slug: finrep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Finrep Trust Center
  slug: finrep-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: finrep
tags:
- Company
- Artificial Intelligence
- Financial Reporting
- SEC Filings
- Accounting
- Fintech
- Compliance
- Disclosure
- EDGAR
website: https://finrep.ai/
---
