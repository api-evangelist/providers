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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Submit customer profile and onboarding signals (KYC, KYB, document verification, sanctions/PEP screening, identity fraud, synthetic ID detection, behavioral biometrics, device intelligence) and receiv
  name: Sardine Customer API
  slug: sardine-customer-api
- description: 'Capture device, network, and behavioral signals from web, iOS, and Android SDKs and resolve them to a Sardine device session for downstream scoring. Powers account takeover protection, bot detection, '
  name: Sardine Device Intelligence API
  slug: sardine-device-api
- description: Submit payment, ACH, wire, card, and crypto transactions for real-time fraud scoring and AML transaction monitoring. Backs Sardine's card chargeback guarantee program and ACH indemnification for unaut
  name: Sardine Transaction API
  slug: sardine-transaction-api
- description: Real-time card authorization fraud scoring for card issuers. Returns an approve/decline/step-up recommendation on each authorization event using Sardine's issuer-specific ML models and configurable ru
  name: Sardine Issuing API
  slug: sardine-issuing-api
- description: Crypto-specific risk and compliance APIs covering wallet screening, on-chain attribution, and Travel Rule messaging for VASPs (Virtual Asset Service Providers). Tracked as Crypto APIs and Crypto Web o
  name: Sardine Crypto API
  slug: sardine-crypto-api
- description: Programmatic access to Sardine's unified case management surface for fraud and AML investigations. Cases are routed through Sardine's "atomic agents" — OSINT search, data analysis, transaction monitor
  name: Sardine Case Management API
  slug: sardine-case-management-api
artifact_total: 32
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.sardine.ai/security
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/sardine-vdp-ess
- group: agent
  href: https://artifacts.apis.io/sardine-ai/llms/sardine-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sardine-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/sardine-ai/well-known/sardine-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sardine-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/sardine-ai/well-known/sardine-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sardine-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sardine-ai/hosts/sardine-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sardine-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sardine-ai/integrations/sardine-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sardine-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sardine-ai/vendors/sardine-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sardine-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sardine.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.sardine.ai/media
- group: company
  title: ''
  type: Website
  url: https://www.sardine.ai/
- group: auth
  href: https://artifacts.apis.io/sardine-ai/security/sardine-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sardine-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sardine-ai/security/sardine-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sardine-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sardine-ai/security/sardine-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sardine-ai-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.sardine.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sardine.ai
- group: docs
  title: Sardine Docs LLMs.txt Index
  type: Documentation
  url: https://docs.sardine.ai/llms.txt
- group: docs
  title: Sardine Docs Home
  type: Documentation
  url: https://docs.sardine.ai/home
- group: start
  title: Getting Started With Risk
  type: GettingStarted
  url: https://docs.sardine.ai/guides/public/getting-started/getting-started
- group: docs
  title: Get Full Documentation Access
  type: Documentation
  url: https://docs.sardine.ai/guides/public/getting-started/apiaccess
- group: docs
  title: Integration Overview
  type: Documentation
  url: https://docs.sardine.ai/guides/public/getting-started/integration-overview
- group: docs
  title: What Powers Sardine
  type: Documentation
  url: https://docs.sardine.ai/guides/public/getting-started/what-powers-sardine
- group: docs
  title: How Sardine Bills
  type: Documentation
  url: https://docs.sardine.ai/guides/public/getting-started/how-sardine-bills
- group: docs
  title: Common Risk Problems
  type: Documentation
  url: https://docs.sardine.ai/guides/public/getting-started/common-risk-problems
- group: docs
  title: Risk Categories Overview
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/overview
- group: docs
  title: Identity Fraud, KYC and AML
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/account-risk/account-risk
- group: docs
  title: Account Takeover
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/account-risk/account-takeover
- group: docs
  title: Business Verification (KYB)
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/account-risk/kyb
- group: docs
  title: Business Risk Operating System
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/business-risk/about-business-risk
- group: docs
  title: Issued Card Fraud
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/card-spending-risk/card-spending
- group: docs
  title: Payment Fraud
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/funding-risk/funding-risk
- group: docs
  title: ACH Indemnification
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/funding-risk/ach-indemnification
- group: docs
  title: Card Chargeback Guarantee
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/funding-risk/card-indemnification
- group: docs
  title: Transaction Monitoring
  type: Documentation
  url: https://docs.sardine.ai/guides/public/risk/transaction-monitoring/transaction-monitoring
- group: operate
  title: Sardine Status
  type: StatusPage
  url: https://status.sardine.ai
- group: auth
  title: Sardine Security Portal
  type: TrustCenter
  url: https://security.sardine.ai
- group: operate
  title: Contact Sardine
  type: Support
  url: https://www.sardine.ai/contact
- group: operate
  title: Risk Support Email
  type: Support
  url: mailto:risksupport@sardine.ai
- group: company
  title: About Sardine
  type: AboutUs
  url: https://www.sardine.ai/about
- group: other
  title: Sardine Customers
  type: CustomerCaseStudies
  url: https://www.sardine.ai/customers
- group: company
  title: ''
  type: Blog
  url: https://www.sardine.ai/blog
- group: company
  title: ''
  type: Careers
  url: https://www.sardine.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sardine-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sardine
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sardine-ai
- group: build
  title: Sardine OpenAPI MCP Server
  type: Tools
  url: https://github.com/sardine-ai/openapi-mcp-server
- group: build
  title: Sardine MCP Server Manager
  type: Tools
  url: https://github.com/sardine-ai/mcp-server-manager
- group: build
  title: Chronon (data platform for AI/ML)
  type: Tools
  url: https://github.com/sardine-ai/chronon
- group: docs
  title: Sardine Mintlify Docs Source
  type: Documentation
  url: https://github.com/sardine-ai/mintlify-docs
- group: commercial
  title: Pricing (contact sales)
  type: Pricing
  url: https://www.sardine.ai/pricing
- group: other
  href: https://artifacts.apis.io/sardine-ai/compliance/sardine-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sardine-ai-compliance.yml
coverage:
  checked: '2026-12-11'
  detail: Documentation is provided as Markdown pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.sardine.ai/home
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25T00:00:00.000Z'
description: Sardine is a San Francisco-based fraud prevention, AML compliance, and risk management platform for fintechs, banks, marketplaces, and crypto VASPs. It unifies onboarding (KYC, KYB, document and bank verification), device intelligence and behavioral biometrics, payment and card fraud scoring, AML transaction monitoring, sanctions screening, and case management into a single risk operating system. Sardine's "agentic" layer applies atomic agents (OSINT, data analysis, transaction monitoring, business due diligence, sanctions screening) to compress investigation time from days to minutes, while Sonar provides cross-industry fraud intelligence across the consortium. The platform serves 400+ enterprise customers including FIS, GoDaddy, Intuit, Nubank, Novo, and bunq, has screened $1.3T+ in payments, and profiled 5.4B+ devices. Sardine has raised ~$170M from Andreessen Horowitz, Visa, Experian, Google Ventures, FIS, and others. Public docs cover the risk landscape and integration
  overview; full API reference, SDKs, and sandbox access are gated and require a Sardine account.
features:
- Agentic AML Ops — atomic agents for OSINT, data analysis, business due diligence, and sanctions screening compress investigations from days to minutes
- Agentic Fraud Ops — agent-assisted review of fraud alerts with audit-ready outputs
- Global KYC and Global KYB onboarding with sanctions and PEP screening
- Identity Verification including document verification, synthetic ID detection, and deepfake detection
- Device Intelligence and Behavioral Biometrics SDKs for web, iOS, and Android (5.4B+ devices profiled)
- Real-time payment fraud detection across card, ACH, wire, and crypto rails ($1.3T+ payments screened)
- Card Chargeback Guarantee Program with liability protection on covered transactions
- ACH Indemnification covering unauthorized returns (R05, R07, R10, R11, R29)
- Issued Card Fraud protection with real-time authorization scoring for card issuers
- Transaction Monitoring for AML compliance with behavioral profiling and customer risk rating
- Sanctions Screening and Customer Risk Rating
- Case Management with unified queues across fraud, AML, credit, and operations
- Sonar — cross-industry fraud intelligence consortium
- Connection Graph for relationship and ring-detection across customers, devices, and accounts
- Rules Engine plus ML models with configurable scoring per use case
- Bot Detection, Account Takeover Protection, Policy Abuse Prevention, Refund Fraud Detection
- Job Applicant Fraud Detection
- Sponsor Banking Risk Management for BaaS sponsor banks
- Credit Underwriting tools and bank/cash flow verification
- Crypto compliance APIs including wallet screening and Travel Rule
- 400+ enterprise customers including FIS, GoDaddy, Intuit, Nubank, Coastal, Experian, Kalshi, Ascensus, Gusto, Deel, Novo, bunq, Prezzee, Raise, SeatGeek, ZoomInfo, LHV, Whop, First Federal Bank of Kansas City
- Investors include Andreessen Horowitz, Visa, Experian, Google Ventures, FIS, Activant Capital, Moody's Analytics, Geodesic Capital, Nyca Partners, Cross Creek Advisors, XYZ Venture Capital, NA Ventures (~$170M total raised)
- 4.9/5 G2 rating
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sardine-ai.png
layout: provider
modified: '2026-05-25'
name: Sardine
nav: Providers
network: true
overview: 'Sardine is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fraud Prevention, AML, Compliance, KYC, and KYB.


  Sardine''s developer surface includes developer portal, documentation, getting-started guide, support, engineering blog, tooling, pricing, and 44 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 17.9
      score: 29.5
      weight: 0.15
    base: 26.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 82.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sardine-ai/sardine-ai-2026-06-20T193433.png
security:
- kind: domain-security
  name: Sardine Domain Security
  slug: sardine-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sardine Vulnerability Disclosure
  slug: sardine-ai-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Sardine Trust Center
  slug: sardine-ai-trust-center
  summary_line: SOC 2
slug: sardine-ai
tags:
- Fraud Prevention
- AML
- Compliance
- KYC
- KYB
- Identity Verification
- Transaction Monitoring
- Device Intelligence
- Behavioral Biometrics
- Risk Management
- Financial Crime
- AI Agents
- Fintech
website: https://www.sardine.ai/
---
