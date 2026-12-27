---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/halborn/plans/halborn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/halborn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/halborn/rate-limits/halborn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/halborn-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.halborn.com/
- group: company
  title: ''
  type: Blog
  url: https://www.halborn.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.halborn.com/blog/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HalbornSecurity
- group: operate
  title: ''
  type: Support
  url: https://www.halborn.com/contact
- group: start
  title: ''
  type: Login
  url: https://one.halborn.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.halborn.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.halborn.com/privacy
- group: agent
  href: https://artifacts.apis.io/halborn/llms/halborn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/halborn-llms.txt
- group: auth
  href: https://artifacts.apis.io/halborn/security/halborn-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/halborn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/halborn/security/halborn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/halborn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/halborn/security/halborn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/halborn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/halborn/security/halborn-trust-center.yml
  title: ''
  type: Compliance
  url: security/halborn-trust-center.yml
- group: design
  href: https://artifacts.apis.io/halborn/conformance/halborn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halborn-conformance.yml
- group: auth
  href: https://artifacts.apis.io/halborn/security/halborn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halborn-domain-security.yml
- group: build
  href: https://artifacts.apis.io/halborn/packages/halborn-packages.yml
  title: ''
  type: Packages
  url: packages/halborn-packages.yml
- group: commercial
  href: https://artifacts.apis.io/halborn/terms/halborn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halborn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halborn/privacy/halborn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/halborn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/halborn/eligibility/halborn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/halborn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/halborn/data-license/halborn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/halborn-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: 'Halborn sells blockchain security assessments as professional services and ships no developer product: its 1,020-URL sitemap contains no /developers, /docs or /api section, docs.halborn.com and api.halborn.com do not resolve at all, and the only authenticated surface — Halborn ONE at one.halborn.com — is an invitation-only client portal whose login page says "Contact your local org-owner for an invitation". It does publish a real llms.txt, which lists services, industries, reports and RSS feeds and names no API.'
  evidence:
  - status: 200
    url: https://www.halborn.com/llms.txt
  - status: 404
    url: https://www.halborn.com/openapi.json
  - status: 0
    url: https://docs.halborn.com/
  - status: 404
    url: https://one.halborn.com/openapi.json
  - status: 404
    url: https://www.halborn.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Halborn is a blockchain and digital-asset cybersecurity firm that sells professional security services rather than a developer product. Its assurance practice covers smart contract assessments, Layer 1 protocol reviews, code security audits, web application and cloud infrastructure penetration testing, red team exercises, and custody and key management assessments; its advisory practice covers AI security, blockchain architecture, compliance readiness, risk assessment, technical due diligence and technical training for banks, exchanges, custodians, tokenization platforms, stablecoin issuers, DeFi protocols, central banks and blockchain infrastructure providers. Halborn publishes its engagement results as a public audit repository, discloses zero-day findings under its own CVE assignment scope as a CVE Numbering Authority, and maintains BVSS, the Blockchain Vulnerability Scoring System. As of August 2026 it publishes no public API, no developer portal and no machine-readable
  contract; its Halborn ONE client platform at one.halborn.com is an invitation-only customer portal.
image: https://www.halborn.com/og-image.jpeg
layout: provider
modified: '2026-08-22'
name: Halborn
nav: Providers
network: true
overview: 'Halborn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Blockchain, and Smart Contracts.


  Halborn''s developer surface includes engineering blog, support, and 20 more developer resources.'
plans:
- name: Halborn Plans Pricing
  plan_count: 0
  slug: halborn-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Halborn Rate Limits
  slug: halborn-rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 24.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/halborn/halborn-2026-10-11T185728.png
security:
- kind: domain-security
  name: Halborn Domain Security
  slug: halborn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Halborn Vulnerability Disclosure
  slug: halborn-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Halborn Trust Center
  slug: halborn-trust-center
  summary_line: SOC 2, SOC 2, ISO/IEC 27001, NIST CSF 2.0
slug: halborn
tags:
- Company
- Security
- Cybersecurity
- Blockchain
- Smart Contracts
- Security Auditing
- Penetration Testing
- Web3
- Vulnerability Disclosure
- Compliance
- Financial Services
- Professional Services
website: https://www.halborn.com/
---
