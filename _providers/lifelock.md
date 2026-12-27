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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://lifelock.norton.com/
- group: agent
  href: https://artifacts.apis.io/lifelock/llms/lifelock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifelock-llms.txt
- group: auth
  href: https://artifacts.apis.io/lifelock/security/lifelock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifelock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lifelock/security/lifelock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lifelock-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gendigital.com/us/en/contact-us/report-a-potential-security-vulnerability/
- group: company
  title: ''
  type: Blog
  url: https://lifelock.norton.com/learn
- group: operate
  title: ''
  type: Support
  url: https://support.norton.com/lifelock/en/us/home/current/help-center
- group: commercial
  title: ''
  type: Pricing
  url: https://lifelock.norton.com/products
- group: start
  title: ''
  type: SignUp
  url: https://lifelock.norton.com/free-trials/free-identity-theft-protection
- group: start
  title: ''
  type: Login
  url: https://my.norton.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.norton.com/legal/lsa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.norton.com/privacy/products-privacy-notice
created: '2026-07-17'
description: 'LifeLock is a consumer identity-theft-protection brand founded in 2005 in Tempe, Arizona and owned by Gen Digital, Inc. (Nasdaq: GEN). It monitors members'' personal information — Social Security numbers, names, addresses, credit applications and public records — for signs of misuse, alerts them through its proprietary Identity Alert System, and provides U.S.-based restoration specialists plus reimbursement coverage when identity theft occurs. Current plans (Core, Advanced, Total) layer on credit-bureau monitoring, dark-web monitoring, automatic data-broker removal, scam support and reimbursement, home-title and SIM-swap monitoring, and the Million Dollar Protection Package. LifeLock is also sold bundled with Norton device security as Norton 360 with LifeLock. It is a direct-to-consumer subscription service and publishes no public developer API, SDKs, or developer portal; its machine-readable surface is a first-party llms.txt at lifelock.norton.com.'
image: https://lifelock.norton.com/content/dam/lifelock/logos/logo_lifelock-by-norton-light-bg.svg
layout: provider
modified: '2026-07-19'
name: LifeLock
nav: Providers
network: true
overview: 'LifeLock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Identity, Identity Theft Protection, and Fraud Prevention.


  LifeLock''s developer surface includes engineering blog, support, pricing, signup flow, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifelock/lifelock-2026-07-25T225042.png
security:
- kind: domain-security
  name: LifeLock Domain Security
  slug: lifelock-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LifeLock Vulnerability Disclosure
  slug: lifelock-vulnerability-disclosure
  summary_line: security.txt
slug: lifelock
tags:
- Company
- Cybersecurity
- Identity
- Identity Theft Protection
- Fraud Prevention
- Credit Monitoring
- Dark Web Monitoring
- Consumer Security
- Privacy
website: https://lifelock.norton.com/
---
