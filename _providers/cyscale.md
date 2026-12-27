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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cyscale/security/cyscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyscale-domain-security.yml
- group: design
  href: https://artifacts.apis.io/cyscale/lifecycle/cyscale-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyscale-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cyscale.com
- group: company
  title: ''
  type: Website
  url: https://cyscale.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cyscale.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cyscale.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cyscale.com
- group: company
  title: ''
  type: Blog
  url: https://cyscale.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://cyscale.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://cyscale.com/free-trial/
- group: start
  title: ''
  type: Login
  url: https://app.cyscale.com
- group: operate
  title: ''
  type: Support
  url: https://cyscale.com/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://cyscale.com/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cyscale
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyscale.com/policies/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyscale.com/policies/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://cyscale.com/policies/security-policy/
- group: commercial
  href: https://artifacts.apis.io/cyscale/terms/cyscale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cyscale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cyscale/privacy/cyscale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cyscale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cyscale/compliance/cyscale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cyscale-compliance.yml
- group: other
  href: https://artifacts.apis.io/cyscale/eligibility/cyscale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cyscale-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cyscale/data-license/cyscale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cyscale-data-license.yml
created: '2026-07-17'
description: Cyscale is an agentless, cloud-native application protection platform (CNAPP) that continuously monitors multi-cloud environments to surface, contextualize, and prioritize security risk. It unifies Cloud Security Posture Management (CSPM), Cloud Infrastructure Entitlement Management (CIEM), Kubernetes Security Posture Management (KSPM), and Data Security Posture Management (DSPM) into a single control plane, using a graph-based "Security Knowledge Graph" to map relationships between misconfigurations, vulnerabilities, identities, and data so teams know what to fix first. Cyscale connects to AWS, Azure, Google Cloud, and identity providers through secure, provider-native mechanisms and maps findings to compliance frameworks such as ISO 27001, SOC 2, PCI DSS, and NIST. Cyscale is a Seedcamp portfolio company; it exposes API keys for CI/CD and developer-tool integrations but does not publish a versioned public REST API specification.
image: https://cyscale.com/static/homepage-og-a1c309aed394cac05774c1d975e81f13.png
layout: provider
modified: '2026-07-18'
name: Cyscale
nav: Providers
network: true
overview: 'Cyscale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Security, CNAPP, CSPM, and CIEM.


  Cyscale''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, and 16 more developer resources.'
random_paper: 20
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 27.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.2
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 28.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cyscale/cyscale-2026-07-25T211102.png
security:
- kind: domain-security
  name: Cyscale Domain Security
  slug: cyscale-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cyscale
tags:
- Company
- Cloud Security
- CNAPP
- CSPM
- CIEM
- KSPM
- DSPM
- Cloud Compliance
- Kubernetes Security
- Cybersecurity
website: https://cyscale.com
---
