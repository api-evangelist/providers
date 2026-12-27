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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://9fin.com
- group: company
  title: ''
  type: Blog
  url: https://9fin.com/insights
- group: operate
  title: ''
  type: ChangeLog
  url: https://9fin.com/insights/product-updates/
- group: start
  title: ''
  type: SignUp
  url: https://www.9fin.com/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/9fin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.9fin.com/terms/terms-of-use/v1.0
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.9fin.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.9fin.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.9fin.com/security
- group: auth
  href: https://artifacts.apis.io/9fin/security/9fin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/9fin-trust-center.yml
- group: design
  href: https://artifacts.apis.io/9fin/conformance/9fin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/9fin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/9fin/security/9fin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/9fin-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/9fin/llms/9fin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/9fin-llms.txt
- group: commercial
  href: https://artifacts.apis.io/9fin/terms/9fin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/9fin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/9fin/compliance/9fin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/9fin-compliance.yml
- group: other
  href: https://artifacts.apis.io/9fin/eligibility/9fin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/9fin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/9fin/ai-preferences/9fin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/9fin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/9fin/data-license/9fin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/9fin-data-license.yml
created: '2026-07-17'
description: 9fin is an AI-native debt market intelligence and data platform for modern credit teams, covering leveraged finance, private credit, distressed debt, high yield bonds, leveraged loans, CLOs, structured credit, and asset-backed finance. Founded in 2016 and headquartered in London, 9fin unifies deep credit data, covenant and financial analysis, expert news and analysis, and AI-powered workflows (covenant analysis, earnings summaries, comparable analysis) in one interface. It powers credit teams at 350+ leading institutions - investment banks, asset managers, hedge funds, law firms, and advisors - and raised a $170M Series C at a $1.3B valuation. 9fin offers an API and Data Services for clients to access its data under agreement, but publishes no open public developer portal or API specification at this time.
image: https://9fin.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.9fin.com over HTTP.
  name: 9FIN MCP Server
  slug: 9fin
modified: '2026-07-17'
name: 9FIN
nav: Providers
network: true
overview: '9FIN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fixed Income, Credit Intelligence, and Leveraged Finance.


  9FIN''s developer surface includes engineering blog, changelog, signup flow, and 15 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    base: 23.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.29
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 24.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/9fin/9fin-2026-07-25T181341.png
security:
- kind: domain-security
  name: 9FIN Domain Security
  slug: 9fin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: 9FIN Trust Center
  slug: 9fin-trust-center
  summary_line: SOC 2 Type II, NIST CSF, GDPR
slug: 9fin
tags:
- Company
- Financial Services
- Fixed Income
- Credit Intelligence
- Leveraged Finance
- Private Credit
- Debt Capital Markets
- Market Data
- Artificial Intelligence
website: https://9fin.com
---
