---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  href: https://artifacts.apis.io/ontra-ai/plans/ontra-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ontra-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ontra-ai/security/ontra-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontra-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ontra.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ontra.ai/products/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.ontra.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ontra.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ontra.ai/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://www.ontra.ai/contact-us/
- group: start
  title: ''
  type: Login
  url: https://app.ontra.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.ontra.ai/demo/
- group: auth
  href: https://artifacts.apis.io/ontra-ai/security/ontra-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ontra-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ontra.ai/products/security-and-privacy/
- group: design
  href: https://artifacts.apis.io/ontra-ai/conformance/ontra-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ontra-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/ontra-ai/terms/ontra-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ontra-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ontra-ai/privacy/ontra-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ontra-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ontra-ai/compliance/ontra-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ontra-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/ontra-ai/eligibility/ontra-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ontra-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ontra-ai/data-license/ontra-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ontra-ai-data-license.yml
created: '2026-07-17'
description: Ontra is an AI-powered contract automation and digital execution platform for private markets. It automates routine legal and compliance workflows for investment firms, investment banks, and law firms, including contract negotiation, entity management (Atlas), in-house negotiation (Accord), automated due-diligence questionnaires (DDQ), investor obligation management (Insight for Funds), structured credit data (Insight for Credit), and reverse KYC services. The platform combines a global network of legal professionals with proprietary AI to summarize, search, compare, and surface data from legal documents, and exposes a read-only MCP server for real-time access to Atlas entity data. Ontra serves more than 1,000 firms including Blackstone, Bain Capital, AllianceBernstein, and Battery Ventures.
image: https://www.ontra.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ontra.ai over HTTP.
  name: Ontra AI MCP Server
  slug: ontra-ai
modified: '2026-07-20'
name: Ontra AI
nav: Providers
network: true
overview: 'Ontra AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Contract Automation, Private Markets, and Entity Management.


  Ontra AI''s developer surface includes pricing, engineering blog, support, signup flow, and 14 more developer resources.'
plans:
- name: Ontra AI Plans Pricing
  plan_count: 9
  slug: ontra-ai-plans-pricing
random_paper: 35
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 27.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 27.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ontra-ai/ontra-ai-2026-08-07T190426.png
security:
- kind: domain-security
  name: Ontra AI Domain Security
  slug: ontra-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ontra AI Trust Center
  slug: ontra-ai-trust-center
  summary_line: SOC 2 Type 2 (all 5 trust services criteria), ISO 27001:2022, ISO 42001, GDPR, CCPA
slug: ontra-ai
tags:
- Company
- Legal Tech
- Contract Automation
- Private Markets
- Entity Management
- Compliance
- Artificial Intelligence
- MCP
website: https://www.ontra.ai
---
