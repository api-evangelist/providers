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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://du.co/
- group: company
  title: ''
  type: Blog
  url: https://du.co/insights/
- group: operate
  title: ''
  type: Support
  url: https://du.co/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://du.co/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://du.co/legal/
- group: auth
  title: ''
  type: TrustCenter
  url: https://du.co/about/trust-and-security/
- group: auth
  title: ''
  type: Compliance
  url: https://du.co/about/trust-and-security/
- group: auth
  title: ''
  type: Security
  url: https://du.co/security-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/duco/security/duco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/duco-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duco/well-known/duco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/duco-security.txt
- group: agent
  href: https://artifacts.apis.io/duco/well-known/duco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duco-well-known.yml
- group: auth
  href: https://artifacts.apis.io/duco/security/duco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duco-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/duco/llms/duco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duco-llms.txt
- group: commercial
  href: https://artifacts.apis.io/duco/terms/duco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/duco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/duco/privacy/duco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/duco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/duco/compliance/duco-compliance.yml
  title: ''
  type: Attestations
  url: compliance/duco-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/duco/data-license/duco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/duco-data-license.yml
created: '2026-07-17'
description: Duco is an AI-powered operational data automation platform for financial services. It helps banks, asset managers, brokers, asset servicers and market infrastructure firms normalize, validate and reconcile any data in the cloud — cutting the time spent on manual data work, reducing operational risk and accelerating front-, middle- and back-office processes. The no-code platform ingests data from any source (including unstructured documents via Adaptive Intelligent Document Processing), then transforms, matches, reconciles and publishes it with full audit and control. Duco's Agentic Workspace layers agentic AI over these operations so agents can handle repetitive extraction, matching and exception-labelling work under human oversight. Use cases span securities and derivatives reconciliation, ETD clearing, OTC confirmations, custody, cash accounts, crypto holdings and transaction/regulatory reporting (EMIR, CFTC, MiFID II, ASIC, MAS, T+1). Customers include HSBC, Deutsche Bank,
  ING, Santander, Northern Trust and Fidelity Digital Assets. Duco is backed by Insight Partners.
image: https://cdn.sanity.io/images/3mfn7e9p/production/60975fc088e68952f8cc42c3b565afea618c04fa-1200x628.png
layout: provider
modified: '2026-07-18'
name: Duco
nav: Providers
network: true
overview: 'Duco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Data Automation, Reconciliation, and Data Quality.


  Duco''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 17.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 19.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duco/duco-2026-07-25T212502.png
security:
- kind: domain-security
  name: Duco Domain Security
  slug: duco-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Duco Vulnerability Disclosure
  slug: duco-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Duco Trust Center
  slug: duco-trust-center
  summary_line: SOC 2 Type 2, ISO 27001
slug: duco
tags:
- Company
- Financial Services
- Data Automation
- Reconciliation
- Data Quality
- Capital Markets
- Regulatory Reporting
- AI Agents
- Fintech
website: https://du.co/
---
