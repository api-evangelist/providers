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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Boosted.ai (Alfa) API delivers personalized, autonomous market insights and conversational investment research to platforms via API, SDK, or embedded UI. Documented endpoints let a client execute '
  name: Boosted.ai API (Alfa)
  slug: boostedai-api-alfa
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.boosted.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.boosted.ai/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.boosted.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.boosted.ai/get-started
- group: start
  title: ''
  type: SignUp
  url: https://alfa-3.boosted.ai/signup
- group: start
  title: ''
  type: Login
  url: https://alfa-3.boosted.ai/login
- group: operate
  title: ''
  type: Support
  url: https://www.boosted.ai/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boosted.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boosted.ai/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.boosted.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.boosted.ai/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.boosted.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/boostedai
- group: auth
  href: https://artifacts.apis.io/boosted/authentication/boosted-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boosted-authentication.yml
- group: design
  href: https://artifacts.apis.io/boosted/conventions/boosted-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boosted-conventions.yml
- group: design
  href: https://artifacts.apis.io/boosted/conformance/boosted-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boosted-conformance.yml
- group: auth
  href: https://artifacts.apis.io/boosted/security/boosted-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boosted-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boosted/security/boosted-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boosted-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boosted/security/boosted-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boosted-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/boosted/mcp/boosted-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/boosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/boosted/llms/boosted-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boosted-llms.txt
- group: other
  href: https://artifacts.apis.io/boosted/compliance/boosted-compliance.yml
  title: ''
  type: Attestations
  url: compliance/boosted-compliance.yml
created: '2026-07-17'
description: Boosted.ai is an agentic AI platform purpose-built for the financial services and investment management industry. Its Alfa product gives portfolio managers, analysts, and wealth and institutional platforms conversational financial chat and autonomous investment agents that automate research, market monitoring, idea generation, and reporting over verified, financial-grade data. Boosted.ai exposes these capabilities to developers through an API, SDK, and embeddable UI so platforms can deliver an investing assistant, an insights feed of agent-generated research, and custom compliant agents inside their own products. The company reports serving 300+ global clients managing $5T+ in assets and is headquartered in New York, with offices in Toronto and San Francisco.
image: https://cdn.prod.website-files.com/67ad5f417c605912a4a03b1b/691e1dfb823530400d9145e7_Meta-Home%203.jpeg
layout: provider
modified: '2026-07-18'
name: Boosted.ai
nav: Providers
network: true
overview: 'Boosted.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Investment Management, and Financial Services.


  Boosted.ai''s developer surface includes documentation, getting-started guide, signup flow, support, authentication, and 17 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boosted/boosted-2026-07-25T203622.png
security:
- kind: authentication
  name: Boosted.ai Authentication
  slug: boosted-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Boosted.ai Domain Security
  slug: boosted-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Boosted.ai Vulnerability Disclosure
  slug: boosted-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Boosted.ai Trust Center
  slug: boosted-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, ISO 27001:2022, ISO 27701, GDPR
slug: boosted
tags:
- Company
- Artificial Intelligence
- Finance
- Investment Management
- Financial Services
- Agents
- Machine Learning
- Research
- Fintech
website: https://www.boosted.ai/
---
