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
api_count: 1
apis:
- description: 'RESTful API for Bitsight security ratings, portfolio and company data, findings, alerts, and cyber threat intelligence. Authenticated with an API token via HTTP Basic over HTTPS; versioned in the URL '
  name: Bitsight API
  slug: bitsight-api
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bitsight.com/rss.xml
- group: company
  title: ''
  type: Website
  url: http://www.bitsight.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.bitsighttech.com/hc/en-us/categories/360005934253-Bitsight-API
- group: docs
  title: ''
  type: Documentation
  url: https://help.bitsighttech.com/hc/en-us/articles/231872628-API-Documentation-Overview
- group: docs
  title: ''
  type: APIReference
  url: https://bitsight.stoplight.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.bitsighttech.com/hc/en-us/sections/4411972074263-Bitsight-API-Guides
- group: operate
  title: ''
  type: Support
  url: https://help.bitsighttech.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.bitsight.com/blog
- group: start
  title: ''
  type: Login
  url: https://service.bitsighttech.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitsight.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitsight.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bitsight/security/bitsight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bitsight-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bitsight.com/security
- group: auth
  href: https://artifacts.apis.io/bitsight/authentication/bitsight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitsight-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitsight/conventions/bitsight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitsight-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitsight/lifecycle/bitsight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitsight-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/bitsight/packages/bitsight-packages.yml
  title: ''
  type: Packages
  url: packages/bitsight-packages.yml
- group: agent
  href: https://artifacts.apis.io/bitsight/well-known/bitsight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitsight-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bitsight/well-known/bitsight-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bitsight-security.txt
- group: agent
  href: https://artifacts.apis.io/bitsight/llms/bitsight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitsight-llms.txt
- group: auth
  href: https://artifacts.apis.io/bitsight/security/bitsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitsight-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bitsight/security/bitsight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bitsight-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitsight/security/bitsight-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bitsight-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bitsight/terms/bitsight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitsight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitsight/privacy/bitsight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitsight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitsight/compliance/bitsight-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bitsight-compliance.yml
- group: other
  href: https://artifacts.apis.io/bitsight/eligibility/bitsight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitsight-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitsight/ai-preferences/bitsight-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitsight-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bitsight/data-license/bitsight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitsight-data-license.yml
created: '2026-07-17'
description: Bitsight is a global cyber risk intelligence platform that combines security ratings, external attack surface management (EASM), third-party risk management (TPRM), and cyber threat intelligence (CTI) in a single data model. Its outside-in, agentless monitoring produces continuously updated security ratings validated against real-world breach likelihood, powering vendor risk workflows, insurance underwriting, and capital-markets portfolio oversight for more than 3,500 organizations across 60+ countries. Bitsight exposes a RESTful HTTP API at api.bitsighttech.com (companies, portfolios, ratings, findings, alerts, and CTI) authenticated with an API token over HTTP Basic, documented in the Bitsight Knowledge Base and an interactive Stoplight reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitsight.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bitsighttech.com over HTTP.
  name: BitSight MCP Server
  slug: bitsight
modified: '2026-10-06'
name: BitSight
nav: Providers
network: true
overview: 'BitSight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cyber Risk, Security Ratings, and Third-Party Risk Management.


  BitSight''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 23 more developer resources.'
random_paper: 22
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 31.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.19
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 34.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitsight/bitsight-2026-07-25T203206.png
security:
- kind: authentication
  name: BitSight Authentication
  slug: bitsight-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BitSight Domain Security
  slug: bitsight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BitSight Vulnerability Disclosure
  slug: bitsight-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: BitSight Trust Center
  slug: bitsight-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, HIPAA
slug: bitsight
tags:
- Company
- Security
- Cyber Risk
- Security Ratings
- Third-Party Risk Management
- Attack Surface Management
- Threat Intelligence
- Vendor Risk
- Risk Management
website: http://www.bitsight.com/
---
