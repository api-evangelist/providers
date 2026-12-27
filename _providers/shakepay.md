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
    mcp_tool_quality: three_quarters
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://shakepay.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.shakepay.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.shakepay.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://shakepay.com/fees
- group: start
  title: ''
  type: SignUp
  url: https://shakepay.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.shakepay.com/master
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.shakepay.com/master/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shakepay
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shakepay.com/
- group: auth
  title: ''
  type: Compliance
  url: https://shakepay.com/security
- group: auth
  title: ''
  type: Security
  url: https://legal.shakepay.com/v/master/bug-bounty-program
- group: agent
  href: https://artifacts.apis.io/shakepay/mcp/shakepay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shakepay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shakepay/llms/shakepay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shakepay-llms.txt
- group: agent
  href: https://artifacts.apis.io/shakepay/well-known/shakepay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shakepay-well-known.yml
- group: auth
  href: https://artifacts.apis.io/shakepay/well-known/shakepay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shakepay-security.txt
- group: auth
  href: https://artifacts.apis.io/shakepay/security/shakepay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shakepay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shakepay/security/shakepay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shakepay-domain-security.yml
- group: design
  href: https://artifacts.apis.io/shakepay/conformance/shakepay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shakepay-conformance.yml
- group: design
  href: https://artifacts.apis.io/shakepay/lifecycle/shakepay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shakepay-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/shakepay/terms/shakepay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shakepay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shakepay/privacy/shakepay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shakepay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shakepay/compliance/shakepay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shakepay-compliance.yml
- group: other
  href: https://artifacts.apis.io/shakepay/eligibility/shakepay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shakepay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shakepay/ai-preferences/shakepay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shakepay-ai-preferences.yml
created: '2026-07-17'
description: Shakepay (Shake Labs Inc.) is a regulated Canadian cryptocurrency platform headquartered in Montreal, Quebec, serving 1,500,000+ Canadians with commission-free buying, selling, and on-chain movement of Bitcoin, Ethereum, and USDC via Interac e-Transfer. Beyond trading it offers a Visa prepaid card that earns up to 1.5% back in bitcoin (#shakepaid), recurring dollar-cost- averaging buys, interest paid weekly in bitcoin on CAD/USD balances, peer-to- peer transfers, bill pay, and the daily ShakingSats reward. Shakepay is a CIRO member, a registered Investment Dealer with the AMF, registered with securities regulators across all Canadian provinces/territories, and a FINTRAC money-services business. It does not currently publish a public developer API; it runs an experimental agent-access MCP surface (mcp.shakepay.com) alongside a public status page, security.txt bug-bounty program, and llms.txt reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shakepay.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.shakepay.com over HTTP; 1 tool listed.
  name: Shakepay MCP Server
  slug: shakepay-agent-access
modified: '2026-07-21'
name: Shakepay
nav: Providers
network: true
overview: 'Shakepay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cryptocurrency, Bitcoin, and Financial Services.


  Shakepay''s developer surface includes engineering blog, pricing, signup flow, and 21 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 19.5
      score: 29.5
      weight: 0.15
    base: 25.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.55
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shakepay/shakepay-2026-09-02T155102.png
security:
- kind: domain-security
  name: Shakepay Domain Security
  slug: shakepay-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Shakepay Vulnerability Disclosure
  slug: shakepay-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shakepay
tags:
- Company
- Payments
- Cryptocurrency
- Bitcoin
- Financial Services
- Canada
- Fintech
website: https://shakepay.com/
---
