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
    markdown_negotiation: true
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.gilion.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gilion.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.gilion.com/talk
- group: start
  title: ''
  type: Login
  url: https://app.gilion.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gilion.com/terms/en-global-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gilion.com/privacy
- group: auth
  href: https://artifacts.apis.io/gilion-formerly-ark/security/gilion-formerly-ark-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gilion-formerly-ark-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gilion.com/
- group: auth
  href: https://artifacts.apis.io/gilion-formerly-ark/security/gilion-formerly-ark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gilion-formerly-ark-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gilion-formerly-ark/terms/gilion-formerly-ark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gilion-formerly-ark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gilion-formerly-ark/eligibility/gilion-formerly-ark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gilion-formerly-ark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gilion-formerly-ark/ai-preferences/gilion-formerly-ark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gilion-formerly-ark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gilion-formerly-ark/data-license/gilion-formerly-ark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gilion-formerly-ark-data-license.yml
created: '2026-07-17'
description: Gilion (formerly ArK) is an AI-powered financial platform, headquartered in Stockholm, that sits between founders and investors to streamline how growth capital is allocated. For companies it offers non-dilutive growth funding for SaaS and technology businesses, including a Growth Loan and Seasonal Credit, underwritten by AI models of a company's trajectory. For banks, funds, and investors it offers an agentic-AI investment platform covering sourcing, due diligence, monitoring, and portfolio reporting. Gilion was rebranded from ArK and is backed by Creandum. The company publishes a public Trust Center (SOC 2 Type 2, CSA STAR, GDPR/CCPA/CPRA) but does not currently expose a public developer API; this profile tracks its security, compliance, and web presence in the API Evangelist network.
image: https://framerusercontent.com/assets/62T62jjetbr3liDfxk2EGXs8ct0.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.gilion.com over HTTP.
  name: Gilion (formerly ArK) MCP Server
  slug: gilion-formerly-ark
modified: '2026-07-19'
name: Gilion (formerly ArK)
nav: Providers
network: true
overview: 'Gilion (formerly ArK) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Growth Financing, and Venture Debt.


  Gilion (formerly ArK)''s developer surface includes engineering blog, signup flow, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 15.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gilion-formerly-ark/gilion-formerly-ark-2026-07-25T215816.png
security:
- kind: domain-security
  name: Gilion (formerly ArK) Domain Security
  slug: gilion-formerly-ark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gilion (formerly ArK) Trust Center
  slug: gilion-formerly-ark-trust-center
  summary_line: SOC 2 Type 2, SOC 2 Type 1, CSA STAR, GDPR, CCPA, CPRA
slug: gilion-formerly-ark
tags:
- Company
- Fintech
- Financial Services
- Growth Financing
- Venture Debt
- Artificial Intelligence
- Investment
- Software-as-a-Service
website: https://www.gilion.com/
---
