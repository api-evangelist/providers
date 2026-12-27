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
  url: https://landh.tech
- group: company
  title: ''
  type: Blog
  url: https://landh.tech/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lupin-Holmes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://landh.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://landh.tech/privacy
- group: agent
  href: https://artifacts.apis.io/lupin-and-holmes/well-known/lupin-and-holmes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lupin-and-holmes-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lupin-and-holmes/well-known/lupin-and-holmes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lupin-and-holmes-security.txt
- group: auth
  href: https://artifacts.apis.io/lupin-and-holmes/security/lupin-and-holmes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lupin-and-holmes-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://landh.tech/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/lupin-and-holmes/security/lupin-and-holmes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lupin-and-holmes-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lupin-and-holmes/terms/lupin-and-holmes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lupin-and-holmes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lupin-and-holmes/privacy/lupin-and-holmes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lupin-and-holmes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lupin-and-holmes/eligibility/lupin-and-holmes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lupin-and-holmes-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lupin-and-holmes/data-license/lupin-and-holmes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lupin-and-holmes-data-license.yml
created: '2026-07-17'
description: Lupin & Holmes is an offensive-security and social-engineering research firm that blends adversarial creativity with rigorous logic to strengthen defensive security practices. Its flagship product, Depi, is a proactive cybersecurity dashboard for software supply-chain protection, giving security teams real-time visibility into dependency vulnerabilities, patch tracking, and risk response. The company also publishes hands-on security research covering supply-chain attacks, dependency confusion, and CI/CD exploitation. It was surfaced as a portfolio company of Seedcamp and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lupin-and-holmes.png
layout: provider
modified: '2026-07-20'
name: Lupin & Holmes
nav: Providers
network: true
overview: 'Lupin & Holmes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, Offensive Security, and Supply Chain Security.


  Lupin & Holmes'' developer surface includes engineering blog and 13 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 8.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lupin-and-holmes/lupin-and-holmes-2026-07-25T225731.png
security:
- kind: domain-security
  name: Lupin & Holmes Domain Security
  slug: lupin-and-holmes-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Lupin & Holmes Vulnerability Disclosure
  slug: lupin-and-holmes-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lupin-and-holmes
tags:
- Company
- Cybersecurity
- Security
- Offensive Security
- Supply Chain Security
- Vulnerability Management
- Social-Engineering
- Security Research
website: https://landh.tech
---
