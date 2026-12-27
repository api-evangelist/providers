---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
api_count: 2
apis:
- description: Strider's hosted Model Context Protocol server, published at app.striderintel.com/app-api/mcp. It advertises itself by name ("Strider MCP") in an RFC 9728 protected-resource metadata document and is p
  name: Strider MCP
  slug: strider-mcp
- description: Shield is Strider's curated nation-state threat-intelligence dataset — high-risk email addresses, malicious domains and multilingual risk keywords tied to state-sponsored actors, refreshed monthly. St
  name: Strider Shield API
  slug: strider-shield-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://striderintel.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://striderintel.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.striderintel.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.striderintel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.striderintel.com/strategic-intelligence/
- group: start
  title: ''
  type: SignUp
  url: https://www.striderintel.com/demo/
- group: start
  title: ''
  type: Login
  url: https://app.striderintel.com/
- group: operate
  title: ''
  type: Support
  url: https://www.striderintel.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.striderintel.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.striderintel.com/newsroom/
- group: other
  title: ''
  type: Resources
  url: https://www.striderintel.com/resources/
- group: company
  title: ''
  type: Partners
  url: https://www.striderintel.com/company/partners/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.striderintel.com/company/strider-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.striderintel.com/company/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.striderintel.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/strider_stock/
- group: agent
  href: https://artifacts.apis.io/strider/llms/strider-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strider-llms.txt
- group: agent
  href: https://artifacts.apis.io/strider/well-known/strider-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strider-well-known.yml
- group: agent
  href: https://artifacts.apis.io/strider/mcp/strider-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/strider-mcp.yml
- group: auth
  href: https://artifacts.apis.io/strider/authentication/strider-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strider-authentication.yml
- group: design
  href: https://artifacts.apis.io/strider/conventions/strider-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strider-conventions.yml
- group: design
  href: https://artifacts.apis.io/strider/conformance/strider-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strider-conformance.yml
- group: auth
  href: https://artifacts.apis.io/strider/security/strider-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strider-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/strider/security/strider-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/strider-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/strider/terms/strider-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/strider-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/strider/privacy/strider-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/strider-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/strider/compliance/strider-compliance.yml
  title: ''
  type: Attestations
  url: compliance/strider-compliance.yml
- group: other
  href: https://artifacts.apis.io/strider/eligibility/strider-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/strider-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/strider/ai-preferences/strider-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/strider-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/strider/data-license/strider-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/strider-data-license.yml
created: '2026-08-05'
description: Strider Technologies is a Salt Lake City, Utah strategic intelligence company founded in 2019 by former intelligence-community professionals. It transforms publicly available open-source data into AI-powered intelligence that helps government agencies, defense contractors, universities, financial institutions and Fortune 100 enterprises identify and mitigate nation-state threats — primarily from China, Russia, North Korea and Iran — targeting their workforce, technology, supply chains and intellectual property. The Strider Strategic Intelligence Platform spans Insights, People Search, Organizations Search, Open Source Software Search, the Data Catalog, the Spark natural-language research agent, and Shield, a curated threat-intelligence dataset of high-risk emails, domains and multilingual keywords that is delivered via API into customer SIEM and DLP systems. The platform is sold direct and through AWS Marketplace under private pricing.
image: https://content.striderintel.com/wp-content/uploads/2025/03/1600x900-Site-Twitter-Thumbnail.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.striderintel.com over HTTP.
  name: Strider MCP
  slug: strider-mcp
modified: '2026-10-06'
name: Strider
nav: Providers
network: true
overview: 'Strider is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Strategic Intelligence, Threat Intelligence, Risk Management, and Security.


  Strider''s developer surface includes engineering blog, documentation, signup flow, support, authentication, and 25 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 26.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.57
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 0.0
  previous_composite: 26.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strider/strider-2026-09-02T161013.png
security:
- kind: authentication
  name: Strider Authentication
  slug: strider-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Strider Domain Security
  slug: strider-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Strider Trust Center
  slug: strider-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, ISO 27701, CSA STAR Level 1, UK Cyber Essentials, GDPR, Data Privacy Framework (EU-U.S., UK Extension, Swiss-U.S.), AWS Foundational Technical Review
slug: strider
tags:
- Company
- Strategic Intelligence
- Threat Intelligence
- Risk Management
- Security
- Supply Chain
- Due Diligence
- Open Source Intelligence
- Artificial Intelligence
- Geopolitical Risk
website: https://www.striderintel.com/
---
