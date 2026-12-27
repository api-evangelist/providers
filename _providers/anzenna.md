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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://anzenna.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.anzenna.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anzenna.ai/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://docs.anzenna.ai/api_reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anzenna.ai/docs/intro
- group: build
  title: ''
  type: Integrations
  url: https://www.anzenna.ai/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.anzenna.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anzenna.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.anzenna.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anzenna.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anzenna.ai/privacy/
- group: agent
  href: https://artifacts.apis.io/anzenna/llms/anzenna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anzenna-llms.txt
- group: agent
  href: https://artifacts.apis.io/anzenna/well-known/anzenna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anzenna-well-known.yml
- group: auth
  href: https://artifacts.apis.io/anzenna/well-known/anzenna-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anzenna-security.txt
- group: auth
  href: https://artifacts.apis.io/anzenna/security/anzenna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anzenna-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anzenna/security/anzenna-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anzenna-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anzenna/well-known/anzenna-security.txt
  title: ''
  type: Security
  url: well-known/anzenna-security.txt
- group: auth
  href: https://artifacts.apis.io/anzenna/security/anzenna-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anzenna-trust-center.yml
- group: design
  href: https://artifacts.apis.io/anzenna/conformance/anzenna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anzenna-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.anzenna.ai/
- group: commercial
  href: https://artifacts.apis.io/anzenna/terms/anzenna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anzenna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anzenna/privacy/anzenna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anzenna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anzenna/eligibility/anzenna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anzenna-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anzenna/data-license/anzenna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anzenna-data-license.yml
created: '2026-07-17'
description: Anzenna is an AI-powered insider risk and SOC platform that gives security teams unified visibility across identity, endpoint, SaaS, and cloud without deploying agents. Founded by former Yahoo and LinkedIn security leaders and based in Redwood City, CA, Anzenna correlates signals from 130+ integrations (Okta, CrowdStrike, Microsoft 365, Google Workspace, Snowflake, Jamf, and more) and uses agentic AI investigation agents to turn insider-risk alerts into fully reasoned case files. The platform covers shadow-AI discovery and control, data loss prevention with behavior- first analytics, identity threat detection, and user activity monitoring, and is SOC 2 Type 2 and Microsoft 365 certified.
image: https://www.anzenna.ai/wp-content/themes/anzenna-theme-v3_15_2/assets/og-homepage.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.anzenna.ai over HTTP.
  name: Anzenna MCP Server
  slug: anzenna
modified: '2026-07-17'
name: Anzenna
nav: Providers
network: true
overview: 'Anzenna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Insider Risk, Cybersecurity, and SOC.


  Anzenna''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, and 18 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 28.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 58.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anzenna/anzenna-2026-07-25T200519.png
security:
- kind: domain-security
  name: Anzenna Domain Security
  slug: anzenna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anzenna Vulnerability Disclosure
  slug: anzenna-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Anzenna Trust Center
  slug: anzenna-trust-center
  summary_line: SOC 2 Type 2, Microsoft 365 Certified
slug: anzenna
tags:
- Company
- Security
- Insider Risk
- Cybersecurity
- SOC
- Data Loss Prevention
- Shadow AI
- Identity
- AI Agents
website: https://anzenna.ai
---
