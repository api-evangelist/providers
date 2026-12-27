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
- group: auth
  href: https://artifacts.apis.io/accordance-ai/security/accordance-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/accordance-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/accordance-ai/security/accordance-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accordance-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/accordance-ai/security/accordance-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/accordance-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/accordance-ai/security/accordance-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/accordance-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/accordance-ai/security/accordance-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/accordance-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/accordance-ai/well-known/accordance-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/accordance-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/accordance-ai/well-known/accordance-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accordance-ai-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://accordance.com
- group: company
  title: ''
  type: About
  url: https://accordance.com/company
- group: auth
  title: ''
  type: SecurityPage
  url: https://accordance.com/security
- group: other
  title: ''
  type: Customers
  url: https://accordance.com/customers
- group: company
  title: ''
  type: Press
  url: https://accordance.com/press
- group: other
  title: ''
  type: Education
  url: https://accordance.com/education
- group: start
  title: ''
  type: SignUp
  url: https://accordance.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.accordance.ai/
- group: operate
  title: ''
  type: Support
  url: https://accordance.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://accordance.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://accordance.com/legal/privacy
- group: agent
  href: https://artifacts.apis.io/accordance-ai/llms/accordance-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accordance-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/accordance-ai/terms/accordance-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accordance-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accordance-ai/privacy/accordance-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accordance-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accordance-ai/compliance/accordance-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accordance-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/accordance-ai/eligibility/accordance-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accordance-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/accordance-ai/ai-preferences/accordance-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/accordance-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/accordance-ai/data-license/accordance-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/accordance-ai-data-license.yml
created: '2026-07-17'
description: Accordance (operated by Agnetic Labs Inc.) is a San Francisco frontier AI platform built for tax, audit, and accounting professionals. Founded by researchers from the Stanford AI Lab, it provides a firmwide agentic AI platform that performs tax research with authoritative code, context, and citations, complex accounting analysis, and audit insight — with visible reasoning and verifiable source citations. Accordance is SOC 2 Type II certified, never trains on customer data, and is backed by Menlo Ventures, Khosla Ventures, General Catalyst, Sequoia Capital, Bain Capital Ventures, and New Enterprise Associates. The product surface is the Accordance application (app.accordance.ai); no public developer API is currently documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accordance-ai.png
layout: provider
modified: '2026-08-08'
name: Accordance Ai
nav: Providers
network: true
overview: 'Accordance Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tax, Accounting, and Audit.


  Accordance Ai''s developer surface includes signup flow, support, and 23 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 19.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.25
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 21.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accordance-ai/accordance-ai-2026-07-25T181441.png
security:
- kind: domain-security
  name: Accordance Ai Domain Security
  slug: accordance-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Accordance Ai Vulnerability Disclosure
  slug: accordance-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Accordance Ai Trust Center
  slug: accordance-ai-trust-center
  summary_line: SOC 2 Type II
slug: accordance-ai
tags:
- Company
- Artificial Intelligence
- Tax
- Accounting
- Audit
- Agents
- Compliance
- Professional Services
website: https://accordance.com
---
