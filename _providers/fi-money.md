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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fi-money/security/fi-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fi-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fi.money
- group: company
  title: ''
  type: About
  url: https://fi.money/about
- group: company
  title: ''
  type: Careers
  url: https://fi.money/careers
- group: operate
  title: ''
  type: Contact
  url: https://fi.money/contact-us
- group: auth
  title: ''
  type: Security
  url: https://fi.money/Fi-Secure
- group: commercial
  title: ''
  type: Privacy
  url: https://fi.money/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fi.money/blog/tnc
- group: operate
  title: ''
  type: FAQ
  url: https://fi.money/FAQs
- group: company
  title: ''
  type: Blog
  url: https://fi.money/insights
- group: start
  title: ''
  type: MCPGettingStarted
  url: https://fi.money/features/getting-started-with-fi-mcp
- group: agent
  title: ''
  type: MCPUsage
  url: https://fi.money/features/using-fi-mcp-for-money-management
- group: agent
  title: ''
  type: MCPFAQ
  url: https://fi.money/FAQs/wealth-analyzer-(fi-mcp)
- group: other
  title: ''
  type: AIFeatures
  url: https://fi.money/features/ai-for-money-management
- group: build
  title: ''
  type: GitHub
  url: https://github.com/epiFi
- group: docs
  title: ''
  type: MCPDocs
  url: https://github.com/epiFi/mcp-docs
- group: agent
  title: ''
  type: MCPDevServer
  url: https://github.com/epiFi/fi-mcp-dev
- group: agent
  title: ''
  type: MCPEndpoint
  url: https://mcp.fi.money:8080/mcp/stream
- group: company
  title: ''
  type: PartnerBank
  url: https://www.federalbank.co.in
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/fi-money
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Bank_on_Fi
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/in/app/fi-money-savings-investments/id1503530120
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=in.fi.money
- group: commercial
  href: https://artifacts.apis.io/fi-money/terms/fi-money-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fi-money-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fi-money/privacy/fi-money-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fi-money-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fi-money/eligibility/fi-money-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fi-money-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fi-money/ai-preferences/fi-money-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fi-money-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fi-money/data-license/fi-money-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fi-money-data-license.yml
created: '2026-05-24'
description: Fi Money is a Bengaluru, India based money-management application and consumer fintech operated by Epifi Technologies, founded in 2019 by ex-Google Pay (Tez) executives Sujith Narayanan and Sumit Gwalani together with Neeraj Bhope and Prasanna Ranganathan. Fi is not a chartered bank; it delivers a millennial-focused mobile experience layered on top of partner RBI-licensed Federal Bank, providing zero-balance digital savings accounts, a Visa debit card, deposits, mutual funds, Indian and US stocks, EPF tracking, credit cards, personal loans, jump-style automated savings rules ("FIT Rules"), and an AI-powered money assistant. Fi has raised roughly US$169M across multiple rounds from investors including Sequoia Capital India (Peak XV), Ribbit Capital, Temasek, Alpha Wave, and B Capital, and serves Indian retail consumers via iOS and Android apps. There is no classic public REST developer API or partner banking-as-a-service surface; Fi's only developer-facing interface is the Fi
  MCP (Model Context Protocol) server — a JSON-RPC streaming endpoint at https://mcp.fi.money:8080/mcp/stream that lets users connect their own Fi account to LLM clients (Claude Desktop, Cursor, Windsurf, Gemini, ChatGPT) and call read-only tools such as fetch_net_worth, fetch_credit_report, fetch_epf_details, fetch_bank_transactions, fetch_mf_transactions, and fetch_stock_transactions to expose their net worth, holdings, EPF balance, credit report, and transactions to AI assistants. A hackathon-friendly mock server (epiFi/fi-mcp-dev, Go) and developer documentation (epiFi/mcp-docs) are published publicly on GitHub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fi-money.png
layout: provider
modified: '2026-05-24'
name: Fi Money
nav: Providers
network: true
overview: 'Fi Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Neobank, Consumer Banking, Personal Finance, and Money Management.


  Fi Money''s developer surface includes privacy policy, FAQ, engineering blog, GitHub presence, and 24 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 20.4
      score: 11.1
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fi-money/fi-money-2026-06-20T181146.png
security:
- kind: domain-security
  name: Fi Money Domain Security
  slug: fi-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fi-money
tags:
- Fintech
- Neobank
- Consumer Banking
- Personal Finance
- Money Management
- Wealth Analyzer
- Mutual Funds
- Stocks
- EPF
- Credit Cards
- Personal Loans
- Savings
- UPI
- India
- Federal Bank
- MCP
- AI Assistant
- Mobile Banking
website: https://fi.money
---
