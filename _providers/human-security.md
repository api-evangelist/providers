---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Bot Defender (formerly PerimeterX Bot Defender) is HUMAN's flagship product for stopping automated traffic against web and mobile properties. A JavaScript sensor and mobile SDKs collect signals from t
  name: HUMAN Bot Defender
  slug: bot-defender
- description: Account Defender protects against account takeover, fake account creation, and post-login abuse by scoring login, signup, and session events with behavioral, device, and credential-intel signals. It i
  name: HUMAN Account Defender
  slug: account-defender
- description: Code Defender is HUMAN's client-side security product, providing runtime visibility and controls for third-party scripts, supply-chain attacks (Magecart, formjacking), and unauthorized data exfiltrati
  name: HUMAN Code Defender
  slug: code-defender
- description: Transaction Abuse Defense extends HUMAN's signals into checkout, payment, and high-value transaction flows to detect carding, payment abuse, gift-card cracking, and similar automated attacks that surv
  name: HUMAN Transaction Abuse Defense
  slug: transaction-abuse-defense
- description: Scraper Protection targets large-scale content scraping by automated agents, including LLM training scrapers and competitive intelligence bots, layering signals from the JS sensor with edge enforcemen
  name: HUMAN Scraper Protection
  slug: scraper-protection
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/human-security/plans/human-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/human-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/human-security/rate-limits/human-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/human-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/human-security/finops/human-security-finops.yml
  title: ''
  type: FinOps
  url: finops/human-security-finops.yml
- group: auth
  href: https://artifacts.apis.io/human-security/security/human-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/human-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/human-security/security/human-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/human-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/human-security/security/human-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/human-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humansecurity.com/
- group: other
  title: ''
  type: Products
  url: https://www.humansecurity.com/products/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.humansecurity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.humansecurity.com/learn/blog/
- group: other
  title: ''
  type: ThreatIntelligence
  url: https://www.humansecurity.com/learn/satori-threat-intelligence-and-research/
- group: company
  title: ''
  type: Careers
  url: https://www.humansecurity.com/company/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/humansecurity/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HUMANSecurityIQ
- group: operate
  title: ''
  type: Contact
  url: https://www.humansecurity.com/contact/
- group: company
  title: ''
  type: News
  url: https://www.humansecurity.com/products/mediaguard/
created: '2026-05-23'
description: 'HUMAN Security (formerly PerimeterX) is an application security company focused on stopping automated abuse: sophisticated bots, account takeover, fake account creation, scraping, ad fraud, client-side supply-chain attacks, and transaction fraud. HUMAN operates the Human Defense Platform, which combines a JavaScript sensor and mobile SDKs running on the client with risk decisioning services on the server side. Products in the platform include Bot Defender (formerly PerimeterX Bot Defender), Account Defender, Credential Intelligence, Transaction Abuse Defense, Ad Fraud Sensor / MediaGuard, Code Defender (client-side script and supply-chain protection), and Scraper Protection. HUMAN is primarily an enterprise vendor — onboarding, sensor configuration, and policy tuning go through the HUMAN portal and a customer success team — but the platform exposes REST APIs and SDKs that engineering teams integrate into web apps, mobile apps, edge workers, and back-end services.'
finops:
- has_sources: false
  method: generated
  name: HUMAN Security Finops
  primary_unit: ''
  service_category: API
  slug: human-security-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/human-security.png
layout: provider
modified: '2026-07-25'
name: HUMAN Security
nav: Providers
network: true
overview: 'HUMAN Security is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Bot Mitigation, Account Takeover, Ad Fraud, Client-Side Security, and Application Security.


  HUMAN Security''s developer surface includes documentation, engineering blog, product news, and 13 more developer resources.'
plans:
- name: HUMAN Security Plans Pricing
  plan_count: 1
  slug: human-security-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: HUMAN Security Rate Limits
  slug: human-security-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 12.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/human-security/human-security-2026-06-20T182929.png
security:
- kind: domain-security
  name: HUMAN Security Domain Security
  slug: human-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HUMAN Security Vulnerability Disclosure
  slug: human-security-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: HUMAN Security Trust Center
  slug: human-security-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: human-security
tags:
- Bot Mitigation
- Account Takeover
- Ad Fraud
- Client-Side Security
- Application Security
- Fraud Prevention
- Bot Defender
- PerimeterX
- JavaScript Sensor
- Edge Security
website: https://www.humansecurity.com/
---
