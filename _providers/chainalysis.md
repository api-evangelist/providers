---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.4
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: Free public REST API that returns whether a given crypto address is identified as sanctioned by OFAC, EU, or UN sanctions authorities. No commercial licence required; widely embedded by wallets, dApps
  name: Chainalysis Sanctions Screening API
  slug: sanctions-screening
- description: 'Enterprise REST API for real-time anti-money-laundering monitoring of crypto transactions - register deposits, withdrawals, and transfers, and receive risk scoring, alerts, and exposure breakdowns by '
  name: Chainalysis KYT API
  slug: kyt-api
- description: 'Enterprise REST API for assessing a wallet''s risk exposure - returns categorised exposure (e.g. darknet markets, sanctions, scams) and a risk score for a given address. Used to gate counterparties at '
  name: Chainalysis Address Screening API
  slug: address-screening
- description: Enterprise REST API exposing Chainalysis's labelled-entity dataset - look up the entity behind a given address (exchange, mixer, sanctioned actor, scam, etc.) and retrieve entity metadata for complian
  name: Chainalysis Entities API
  slug: entities-api
- description: Investigation product for tracing funds across blockchains - graph explorer, address clustering, and case management used by law enforcement, government, and private investigators. Web UI plus complem
  name: Chainalysis Reactor
  slug: reactor
- description: Managed investigation service where Chainalysis analysts conduct or assist with crypto-related investigations on behalf of customers, including expert testimony, asset recovery support, and intelligen
  name: Chainalysis Crypto Investigations
  slug: crypto-investigations
- description: AI-powered triage product for instant assessment of crypto addresses and transactions - surfaces key risk and entity context to speed up investigations and compliance reviews.
  name: Chainalysis Rapid
  slug: rapid
- description: Tool for scanning recovered seed phrases against the blockchain to identify wallets holding seizable cryptocurrency, used in law-enforcement asset-seizure workflows.
  name: Chainalysis Wallet Scan
  slug: wallet-scan
- description: Risk-profile product for Virtual Asset Service Providers - assesses exchanges and other VASPs against AML, sanctions, and counterparty risk criteria for use in correspondent and partnership decisions.
  name: Chainalysis VASP Risking
  slug: vasp-risking
- description: Stablecoin-focused risk product that evaluates the risk profile of individual stablecoins, their issuers, and circulation patterns.
  name: Chainalysis Sentinel
  slug: sentinel
- description: Web3 security product (acquired by Chainalysis) that monitors smart contracts and on-chain activity in real time to detect and prevent exploits, governance attacks, and protocol risk events.
  name: Hexagate (Chainalysis)
  slug: hexagate
- description: AI-powered fraud prevention product (acquired by Chainalysis) that identifies scams and fraud-victim relationships to help exchanges and payment platforms intervene before funds are sent to bad actors
  name: Alterya (Chainalysis)
  slug: alterya
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/chainalysis/finops/chainalysis-finops.yml
  title: ''
  type: FinOps
  url: finops/chainalysis-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.chainalysis.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.chainalysis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.chainalysis.com/
- group: operate
  title: ''
  type: Support
  url: https://support.chainalysis.com/hc/en-us
- group: other
  title: ''
  type: Sanctions
  url: https://go.chainalysis.com/chainalysis-oracle-docs.html
- group: company
  title: ''
  type: Blog
  url: https://www.chainalysis.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chainalysis
- group: start
  title: ''
  type: SignUp
  url: https://www.chainalysis.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chainalysis.com/msa1023/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chainalysis.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chainalysis.com/
- group: auth
  title: ''
  type: Security
  url: https://www.chainalysis.com/vulnerability-disclosure-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.chainalysis.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.chainalysis.com/legal/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chainalysis/
- group: other
  title: ''
  type: X
  url: https://x.com/chainalysis
- group: agent
  href: https://artifacts.apis.io/chainalysis/llms/chainalysis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainalysis-llms.txt
- group: build
  href: https://artifacts.apis.io/chainalysis/packages/chainalysis-packages.yml
  title: ''
  type: Packages
  url: packages/chainalysis-packages.yml
- group: build
  href: https://artifacts.apis.io/chainalysis/packages/chainalysis-packages.yml
  title: ''
  type: SDKs
  url: packages/chainalysis-packages.yml
- group: auth
  href: https://artifacts.apis.io/chainalysis/authentication/chainalysis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chainalysis-authentication.yml
- group: design
  href: https://artifacts.apis.io/chainalysis/errors/chainalysis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chainalysis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chainalysis/lifecycle/chainalysis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chainalysis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chainalysis/conventions/chainalysis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chainalysis-conventions.yml
- group: design
  href: https://artifacts.apis.io/chainalysis/conformance/chainalysis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chainalysis-conformance.yml
- group: auth
  href: https://artifacts.apis.io/chainalysis/security/chainalysis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chainalysis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chainalysis/security/chainalysis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainalysis-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/chainalysis/rate-limits/chainalysis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chainalysis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chainalysis/plans/chainalysis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chainalysis-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/chainalysis/terms/chainalysis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chainalysis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chainalysis/privacy/chainalysis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chainalysis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chainalysis/compliance/chainalysis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chainalysis-compliance.yml
- group: other
  href: https://artifacts.apis.io/chainalysis/eligibility/chainalysis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chainalysis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chainalysis/ai-preferences/chainalysis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chainalysis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chainalysis/data-license/chainalysis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chainalysis-data-license.yml
created: '2026-05-23'
description: Chainalysis is a blockchain analysis company providing data, software, and research to government agencies, exchanges, banks, and crypto businesses for compliance, investigation, and risk management. Core products include KYT (real-time transaction monitoring), Address Screening, the publicly hosted Sanctions API, Reactor (investigations and fund tracing), Crypto Investigations, Wallet Scan, Rapid (AI-assisted triage), VASP Risking, and Sentinel (stablecoin risk). Security-side products include Hexagate (web3 threat prevention) and Alterya (fraud prevention). Most APIs are REST-based and gated behind enterprise contracts, except the free public Sanctions Screening API.
finops:
- has_sources: true
  method: derived
  name: Chainalysis Finops
  primary_unit: ''
  service_category: ''
  slug: chainalysis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chainalysis.png
layout: provider
modified: '2026-08-27'
name: Chainalysis
nav: Providers
network: true
overview: 'Chainalysis is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, AML, Transaction Monitoring, Sanctions, and Investigations.


  Chainalysis'' developer surface includes documentation, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
plans:
- name: Chainalysis Plans Pricing
  plan_count: 1
  slug: chainalysis-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Chainalysis Rate Limits
  slug: chainalysis-rate-limits
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 38.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.41
  coverage:
    artifact_dirs: 27
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 41.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chainalysis/chainalysis-2026-06-20T174208.png
security:
- kind: authentication
  name: Chainalysis Authentication
  slug: chainalysis-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Chainalysis Domain Security
  slug: chainalysis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chainalysis Vulnerability Disclosure
  slug: chainalysis-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Chainalysis Trust Center
  slug: chainalysis-trust-center
  summary_line: verified, verified_note, claimed_indirect
slug: chainalysis
tags:
- Compliance
- AML
- Transaction Monitoring
- Sanctions
- Investigations
- Blockchain Analytics
- Risk Management
- Cryptocurrency
website: https://www.chainalysis.com/
---
