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
  type: Blog
  url: https://co2ai.com/insights
- group: company
  title: ''
  type: Website
  url: https://co2ai.com/
- group: start
  title: ''
  type: SignUp
  url: https://co2ai.com/request-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://co2ai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://co2ai.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://careers.co2ai.com/
- group: auth
  title: ''
  type: Compliance
  url: https://co2ai.com/platform/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.co2ai.com/
- group: auth
  href: https://artifacts.apis.io/co2-ai/security/co2-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/co2-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/co2-ai/llms/co2-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/co2-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/co2-ai/terms/co2-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/co2-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/co2-ai/privacy/co2-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/co2-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/co2-ai/compliance/co2-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/co2-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/co2-ai/eligibility/co2-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/co2-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/co2-ai/data-license/co2-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/co2-ai-data-license.yml
created: '2026-07-17'
description: CO2 AI is an enterprise sustainability platform that helps organizations measure, reduce, and report carbon emissions across their entire value chain. It combines trustworthy emissions data, AI-powered workflows, and supply-chain collaboration to baseline and track Scope 1, 2, and 3 corporate footprints, compute audit-ready product carbon footprints (PCF) at scale across thousands of SKUs (PACT, TfS, PEF, ISO aligned), engage suppliers for primary data, and build decarbonization plans ranked by Marginal Abatement Cost. Backed by Partech and surfaced to the API Evangelist network as a climate-sector company profile. No public developer API is published as of this enrichment pass; the profile captures the company's security, trust, and legal surface.
image: https://co2ai.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: CO2 AI
nav: Providers
network: true
overview: 'CO2 AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Sustainability, Carbon Accounting, and Carbon Footprint.


  CO2 AI''s developer surface includes engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/co2-ai/co2-ai-2026-07-25T205808.png
security:
- kind: domain-security
  name: CO2 AI Domain Security
  slug: co2-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: CO2 AI Trust Center
  slug: co2-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: co2-ai
tags:
- Company
- Climate
- Sustainability
- Carbon Accounting
- Carbon Footprint
- ESG
- Decarbonization
- Supply Chain
- Enterprise Software
website: https://co2ai.com/
---
