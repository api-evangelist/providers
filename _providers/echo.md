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
- group: auth
  href: https://artifacts.apis.io/echo/security/echo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/echo-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.echo.ai/
- group: auth
  href: https://artifacts.apis.io/echo/security/echo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/echo-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.echo.ai/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/echo/security/echo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echo-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.echo.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.echo.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.echohq.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.echo.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.echo.ai/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.echo.ai/
- group: commercial
  href: https://artifacts.apis.io/echo/terms/echo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/echo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/echo/privacy/echo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/echo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/echo/eligibility/echo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/echo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/echo/ai-preferences/echo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/echo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/echo/data-license/echo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/echo-data-license.yml
created: '2026-07-17'
description: Echo is a software supply-chain security company that delivers vulnerability-free (CVE-free), secure-by-design base container images, language libraries, hardened virtual machines, serverless runtimes, and OS packages. Its artifacts are built as drop-in replacements so engineering teams eliminate known CVEs across their software supply chain without changing application code, cutting remediation toil and easing compliance with frameworks like FedRAMP, FIPS, PCI DSS, DORA, and the EU Cyber Resilience Act. Echo operates as a CVE Numbering Authority (CNA) and publishes a Trust Center with SOC 2 Type 2, ISO/IEC 27001:2022, and FIPS 140-3 assurance. The company is backed by GGV Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/echo.png
layout: provider
modified: '2026-07-19'
name: Echo
nav: Providers
network: true
overview: 'Echo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Supply Chain Security, Container Security, and Vulnerability Management.


  Echo''s developer surface includes engineering blog, pricing, and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 20.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/echo/echo-2026-07-25T212737.png
security:
- kind: domain-security
  name: Echo Domain Security
  slug: echo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Echo Vulnerability Disclosure
  slug: echo-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Echo Trust Center
  slug: echo-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, FIPS 140-3
slug: echo
tags:
- Company
- Security
- Supply Chain Security
- Container Security
- Vulnerability Management
- DevSecOps
- Compliance
- Open Source
website: https://www.echo.ai/
---
