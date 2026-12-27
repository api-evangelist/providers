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
  url: https://clearvector.com
- group: company
  title: ''
  type: Blog
  url: https://clearvector.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://clearvector.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.clearvector.com/
- group: start
  title: ''
  type: Login
  url: https://app.clearvector.com/
- group: operate
  title: ''
  type: Support
  url: https://clearvector.com/company/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearvector.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearvector.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clearvector
- group: auth
  title: ''
  type: Security
  url: https://clearvector.com/security
- group: auth
  href: https://artifacts.apis.io/clearvector/security/clearvector-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clearvector-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clearvector/security/clearvector-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearvector-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clearvector/terms/clearvector-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearvector-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clearvector/privacy/clearvector-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearvector-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clearvector/eligibility/clearvector-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearvector-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clearvector/data-license/clearvector-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clearvector-data-license.yml
created: '2026-07-17'
description: ClearVector is an identity-driven detection and response platform for cloud production environments. It attributes every action in real time to human, non-human, and third-party identities across AWS, GCP, and Azure, threading together activity across GitHub, CI/CD pipelines, cloud control planes, and runtime (EC2, Lambda, containers). Per-customer predictive behavioral models surface risky behavior, and one-click isolation contains compromised identities and resources without disrupting production. Offered as SaaS, an Enterprise plan, and a ClearVector Private SaaS deployment for teams that need complete infrastructure control. Backed by Menlo Ventures. Surfaced as a portfolio-company lead and enriched by the API Evangelist pipeline; ClearVector publishes no public developer API, OpenAPI, or documentation surface — the product is delivered through a login-gated application at app.clearvector.com.
image: https://cdn.prod.website-files.com/68b0a9e33432bb72265045ac/691791a1fe9fb0f0556a2db8_OGI%20-CV.png
layout: provider
modified: '2026-07-18'
name: Clearvector
nav: Providers
network: true
overview: 'Clearvector is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, Detection and Response, and Identity.


  Clearvector''s developer surface includes engineering blog, pricing, signup flow, support, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.5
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
screenshot: https://apis.io/screenshots/clearvector/clearvector-2026-07-25T205555.png
security:
- kind: domain-security
  name: Clearvector Domain Security
  slug: clearvector-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clearvector Vulnerability Disclosure
  slug: clearvector-vulnerability-disclosure
  summary_line: contact published
slug: clearvector
tags:
- Company
- Security
- Cloud Security
- Detection and Response
- Identity
- Threat Detection
- Incident Response
- Cloud
website: https://clearvector.com
---
