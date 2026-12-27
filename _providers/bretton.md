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
- group: company
  title: ''
  type: Website
  url: https://www.bretton.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bretton.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bretton.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.bretton.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bretton.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bretton.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bretton.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.bretton.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bretton.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.bretton.com/
- group: agent
  href: https://artifacts.apis.io/bretton/llms/bretton-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bretton-llms.txt
- group: design
  href: https://artifacts.apis.io/bretton/lifecycle/bretton-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bretton-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bretton/conformance/bretton-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bretton-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bretton/security/bretton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bretton-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bretton/security/bretton-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bretton-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bretton/security/bretton-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bretton-vulnerability-disclosure.yml
- group: company
  title: ''
  type: About
  url: https://www.bretton.com/company
- group: company
  title: ''
  type: Newsroom
  url: https://www.bretton.com/newsroom
- group: start
  title: ''
  type: SignUp
  url: https://app.bretton.com
- group: operate
  title: ''
  type: Support
  url: https://www.bretton.com/book-demo
- group: commercial
  href: https://artifacts.apis.io/bretton/terms/bretton-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bretton-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bretton/privacy/bretton-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bretton-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bretton/compliance/bretton-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bretton-compliance.yml
- group: other
  href: https://artifacts.apis.io/bretton/eligibility/bretton-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bretton-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bretton/ai-preferences/bretton-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bretton-ai-preferences.yml
created: '2026-07-17'
description: Bretton AI (formerly Greenlite AI) is a San Francisco fintech building AI-native operational infrastructure for financial institutions' back-office and financial-crime-compliance workflows. Its audit-ready AI agents automate AML alert investigation, KYC/CDD/EDD, sanctions screening, and transaction monitoring inside a bank's existing systems, replacing traditional BPO with agentic automation backed by QA/QC and full audit trails. The platform ships 30+ pre-built skills, 180+ data sources, a natural-language agent builder, and native connectors to core banking, document review, and compliance systems. Bretton is used by OCC-, FDIC-, and Federal Reserve-regulated banks and platforms including Robinhood, Mercury, Gusto, Lead Bank, and Coastal Community Bank, and raised a $75M Series B led by Sapphire Ventures (with Greylock, Thomson Reuters Ventures, and Canvas Ventures) in February 2026. The developer documentation portal is access-gated and there is no public API.
image: https://cdn.prod.website-files.com/695ee158104b9c8342c9fd7e/6a440425431eff52b8bd9909_Open%20Graph.jpeg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.bretton.com over HTTP.
  name: Bretton MCP Server
  slug: bretton
modified: '2026-08-08'
name: Bretton
nav: Providers
network: true
overview: 'Bretton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, RegTech, Financial Crime Compliance, and AML.


  Bretton''s developer surface includes documentation, engineering blog, signup flow, support, and 21 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 14.3
  previous_composite: 20.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bretton/bretton-2026-07-25T203754.png
security:
- kind: domain-security
  name: Bretton Domain Security
  slug: bretton-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bretton Vulnerability Disclosure
  slug: bretton-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Bretton Trust Center
  slug: bretton-trust-center
  summary_line: SOC 2 Type II, GDPR
slug: bretton
tags:
- Company
- Fintech
- RegTech
- Financial Crime Compliance
- AML
- KYC
- AI Agents
- Compliance
- Financial Services
website: https://www.bretton.com/
---
