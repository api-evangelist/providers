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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://cyberwrite.com
- group: docs
  title: ''
  type: Documentation
  url: https://cyberwrite.com/platform
- group: company
  title: ''
  type: Blog
  url: https://cyberwrite.com/blog
- group: operate
  title: ''
  type: Support
  url: https://cyberwrite.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://cyberwrite.com/trycyberwrite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyberwrite.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyberwrite.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/cyberwrite/llms/cyberwrite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyberwrite-llms.txt
- group: agent
  href: https://artifacts.apis.io/cyberwrite/well-known/cyberwrite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyberwrite-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cyberwrite/security/cyberwrite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyberwrite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cyberwrite/security/cyberwrite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cyberwrite-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://cyberwrite.com/security/responsible-disclosure
created: '2026-07-17'
description: Cyberwrite is an AI-powered cyber insurance intelligence platform that turns raw data into explainable, defensible financial decisions for the cyber insurance lifecycle. Founded in 2016 and operating from Tel Aviv and New York, its platform combines the 4SEEN AI risk-profiling algorithm with Vivaldi cyber insurance orchestration to deliver real-time cyber risk analytics, cyber risk quantification, third-party risk management, and cyber catastrophe (accumulation) modeling. Users enter a company name, URL, industry, and country and receive a one-page cyber risk report in under a minute, with coverage spanning the vast majority of businesses globally in multiple languages. Cyberwrite delivers its data to insurers, reinsurers, brokers, MGAs, corporates, ILS investors, and private equity firms in real time through the Cyberwrite API for underwriting automation and aggregated portfolio risk management. Partners include Markel, Howden, HSB, Mastercard Start Path, and Navacord. Added
  to the API Evangelist network via the speedinvest portfolio and enriched here from Cyberwrite's public web surface.
image: https://media.base44.com/images/public/69e67661393eedbc9cf9b581/ae1877b28_Screenshot2026-04-27at154951.png
layout: provider
modified: '2026-07-18'
name: Cyberwrite
nav: Providers
network: true
overview: 'Cyberwrite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cyber Insurance, Cyber Risk, Insurtech, and Risk Quantification.


  Cyberwrite''s developer surface includes documentation, engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cyberwrite/cyberwrite-2026-07-25T211032.png
security:
- kind: domain-security
  name: Cyberwrite Domain Security
  slug: cyberwrite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cyberwrite Vulnerability Disclosure
  slug: cyberwrite-vulnerability-disclosure
  summary_line: no policy recorded
slug: cyberwrite
tags:
- Company
- Cyber Insurance
- Cyber Risk
- Insurtech
- Risk Quantification
- Catastrophe Modeling
- Underwriting
- Third-Party Risk Management
- Security Ratings
website: https://cyberwrite.com
---
