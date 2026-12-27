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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.hummingbird.co
- group: operate
  title: ''
  type: Support
  url: https://info.hummingbird.co/support
- group: company
  title: ''
  type: Blog
  url: https://www.hummingbird.co/resources
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hummingbird.co/resources?category=Product
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hummingbird.co/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.hummingbird.co/demo
- group: auth
  href: https://artifacts.apis.io/hummingbird/security/hummingbird-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hummingbird-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hummingbird.co/
- group: auth
  title: ''
  type: Security
  url: https://www.hummingbird.co/security
- group: auth
  href: https://artifacts.apis.io/hummingbird/security/hummingbird-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hummingbird-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hummingbird/security/hummingbird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hummingbird-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hummingbird/llms/hummingbird-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hummingbird-llms.txt
- group: other
  href: https://artifacts.apis.io/hummingbird/privacy/hummingbird-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hummingbird-privacy-policy.yml
created: '2026-07-17'
description: Hummingbird is an AI-powered compliance operations platform for financial institutions and fintechs. It automates customer screening (sanctions, PEP, and adverse-media checks), transaction monitoring for financial crime, investigations and case management, and regulatory reporting including automated SAR, STR, and CTR filing. Hummingbird orchestrates risk and anti-money-laundering (AML) workflows across a connected app marketplace of 50+ integrations, and exposes custom two-way integration APIs provisioned through its partnerships team. The company is SOC 2 and ISO 27001 certified and backed by Homebrew.
image: https://www.hummingbird.co/hubfs/sr-hummingbird/Images/Group%203465839.svg
layout: provider
modified: '2026-07-19'
name: Hummingbird
nav: Providers
network: true
overview: 'Hummingbird is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Compliance, RegTech, and AML.


  Hummingbird''s developer surface includes support, engineering blog, changelog, signup flow, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.59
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
    operational_transparency: 23.8
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hummingbird/hummingbird-2026-07-25T221721.png
security:
- kind: domain-security
  name: Hummingbird Domain Security
  slug: hummingbird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hummingbird Vulnerability Disclosure
  slug: hummingbird-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: Hummingbird Trust Center
  slug: hummingbird-trust-center
  summary_line: SOC 2, ISO 27001
slug: hummingbird
tags:
- Company
- Fintech
- Compliance
- RegTech
- AML
- Financial Crime
- Transaction Monitoring
- Regulatory Reporting
website: https://www.hummingbird.co
---
