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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://raven.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.raven.io
- group: company
  title: ''
  type: Blog
  url: https://raven.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://raven.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raven.io/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raven.io/privacy-policy
- group: agent
  href: https://artifacts.apis.io/raven/llms/raven-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raven-llms.txt
- group: build
  href: https://artifacts.apis.io/raven/packages/raven-packages.yml
  title: ''
  type: Packages
  url: packages/raven-packages.yml
- group: auth
  href: https://artifacts.apis.io/raven/security/raven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raven-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/raven/terms/raven-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raven-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raven/privacy/raven-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raven-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raven/eligibility/raven-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raven-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/raven/data-license/raven-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raven-data-license.yml
created: '2026-07-17'
description: Raven is a runtime security platform that protects applications from the inside, detecting and preventing malicious code execution as it happens rather than relying only on perimeter defenses. Its capabilities span Runtime Prevention (blocking exploit execution regardless of CVE availability), Runtime ADR (application-level attack detection and response with forensics), Runtime AI-Agents (discovering and monitoring AI agents in an environment), Runtime SCA (prioritizing vulnerable dependencies by actual execution), and Runtime Gatekeeper (keeping risky applications out of production). The platform is self-hosted on Kubernetes, deployed via Helm/OCI charts and a sensor operator across AWS, Azure, and GCP, and is positioned as an application-level alternative to WAF, EDR, RASP, SCA, and ASPM tools. Raven is a portfolio company of Norwest Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/raven.png
layout: provider
modified: '2026-07-20'
name: Raven
nav: Providers
network: true
overview: 'Raven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, Runtime Security, and Cybersecurity.


  Raven''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 15.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raven/raven-2026-09-02T152922.png
security:
- kind: domain-security
  name: Raven Domain Security
  slug: raven-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: raven
tags:
- Company
- Security
- Application Security
- Runtime Security
- Cybersecurity
- Cloud Security
- Kubernetes
- Vulnerability Management
website: https://raven.io
---
