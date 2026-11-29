---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: SEON Agentic Access
  operation_count: 7
  slug: seon-tech-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 11
apis:
- description: SEON Device Intelligence is the device-fingerprinting product surfaced through JavaScript, iOS, Android, Flutter, React Native, Cordova, and Unity SDKs. Captured device signals (True Device ID, hashes
  name: SEON Device Intelligence
  slug: device-intelligence
- description: SEON Identity Verification (IDV) is an AI-powered identity verification product combining document checks, biometric liveness, and enriched fraud signals. Integration is via native iOS and Android SDK
  name: SEON Identity Verification
  slug: idv
- description: SEON Orchestration lets customers compose multi-step fraud, KYC, and risk workflows that combine SEON enrichment with third-party providers. Integration is via the Orchestration SDKs for iOS, Android,
  name: SEON Orchestration
  slug: orchestration
- description: User Session Monitoring streams in-session behavioral, device, and risk signals for continuous account-takeover and session-hijacking detection across web, iOS, and Android. Delivered via dedicated St
  name: SEON User Session Monitoring
  slug: user-session-monitoring
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The AML API from SEON — 1 operation(s) for aml.
  name: SEON AML API
  slug: seon-tech-aml-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The BIN API from SEON — 1 operation(s) for bin.
  name: SEON BIN API
  slug: seon-tech-bin-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The Email API from SEON — 1 operation(s) for email.
  name: SEON Email API
  slug: seon-tech-email-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The Fraud API from SEON — 1 operation(s) for fraud.
  name: SEON Fraud API
  slug: seon-tech-fraud-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The IP API from SEON — 1 operation(s) for ip.
  name: SEON IP API
  slug: seon-tech-ip-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: The Phone API from SEON — 1 operation(s) for phone.
  name: SEON Phone API
  slug: seon-tech-phone-api
- baseURL: https://api.seon.io/SeonRestService/fraud-api/v2/
  baseurl_source: declared
  description: Transaction outcome labeling for machine-learning feedback.
  name: SEON Labels API
  slug: seon-tech-labels-api
artifact_total: 30
collections:
- collection_type: open
  name: SEON AML API
  slug: open-seon-tech-aml-api
- collection_type: open
  name: SEON AML BIN API
  slug: open-seon-tech-bin-api
- collection_type: open
  name: SEON AML Email API
  slug: open-seon-tech-email-api
- collection_type: open
  name: SEON AML Fraud API
  slug: open-seon-tech-fraud-api
- collection_type: open
  name: SEON AML IP API
  slug: open-seon-tech-ip-api
- collection_type: open
  name: SEON REST AML Labels API
  slug: open-seon-tech-labels-api
- collection_type: open
  name: SEON AML Phone API
  slug: open-seon-tech-phone-api
- collection_type: open
  name: SEON API
  slug: open-seon-tech
- collection_type: open
  name: SEON REST API
  slug: open-seon
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/seon/overview
- group: other
  href: https://artifacts.apis.io/seon-tech/capabilities/seon-tech-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/seon-tech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/seon-tech/agentic-access/seon-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seon-tech-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/seon-tech/security/seon-tech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seon-tech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/seon-tech/security/seon-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seon-tech-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/seon-tech/authentication/seon-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seon-tech-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://seon.io/
- group: start
  title: ''
  type: Portal
  url: https://docs.seon.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seon.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.seon.io/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.seon.io/api-reference/introduction
- group: start
  title: ''
  type: Signup
  url: https://admin.seon.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://admin.seon.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://seon.io/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seon.io/
- group: company
  title: ''
  type: Blog
  url: https://seon.io/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://seon.io/resources/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seon.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seon.io/privacy-policy/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://seon.io/security/
- group: auth
  title: ''
  type: ResponsibleDisclosure
  url: https://seon.io/rdp/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seontechnologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seon-tech
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/seon_tech
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/seon-technologies
- group: other
  title: ''
  type: Customers
  url: https://seon.io/customers/
- group: other
  title: ''
  type: CaseStudies
  url: https://seon.io/case-studies/
- group: company
  title: ''
  type: Careers
  url: https://seon.io/careers/
- group: operate
  title: ''
  type: ContactUs
  url: https://seon.io/contact-us/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.seon.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/seon-tech/plans/seon-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seon-tech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seon-tech/rate-limits/seon-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seon-tech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/seon-tech/finops/seon-tech-finops.yml
  title: ''
  type: FinOps
  url: finops/seon-tech-finops.yml
- group: other
  href: https://artifacts.apis.io/seon-tech/privacy/seon-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seon-tech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seon-tech/compliance/seon-tech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/seon-tech-compliance.yml
created: '2026-05-25'
description: SEON is a Budapest-headquartered fraud prevention, AML compliance, and digital footprint analysis platform that exposes a modular REST API for fraud scoring, identity verification, email enrichment, phone enrichment, IP intelligence, BIN lookup, AML screening, device intelligence, and identity verification (IDV). SEON combines real-time enrichment of email, phone, IP, BIN, and device signals with customer-defined rules and machine learning to score risk and prevent fraud, account takeover, multi-accounting, and money laundering across digital channels.
finops:
- has_sources: true
  method: derived
  name: SEON Finops
  primary_unit: subscription
  service_category: ''
  slug: seon-tech-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seon-tech.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.seon.io over HTTP.
  name: SEON MCP Server
  slug: seon-tech
modified: '2026-08-08'
name: SEON
nav: Providers
network: true
overview: 'SEON is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including AML API, BIN API, Email API, and 8 more. Tagged areas include AML Compliance, Device Intelligence, Digital Footprint, Fraud Prevention, and Identity Verification.


  The SEON catalog on APIs.io includes 1 Spectral governance ruleset.


  SEON''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: SEON Plans Pricing
  plan_count: 2
  slug: seon-tech-plans-pricing
- name: SEON Price Estimates
  plan_count: 0
  slug: seon-tech-price-estimates
random_paper: 18
rate_limits:
- limit_count: 5
  name: SEON Rate Limits
  slug: seon-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SEON API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: seon-tech-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 53.5
    catalog_earned_first_party: 8.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 13.6
    contract_quality: 56.8
    developer_ergonomics: 63.1
    discoverability: 71.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/seon-tech/seon-tech-2026-06-20T193713.png
security:
- kind: authentication
  name: SEON Authentication
  slug: seon-tech-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SEON Domain Security
  slug: seon-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SEON Trust Center
  slug: seon-tech-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: seon-tech
tags:
- AML Compliance
- Device Intelligence
- Digital Footprint
- Fraud Prevention
- Identity Verification
- Risk Scoring
website: https://seon.io/
---
