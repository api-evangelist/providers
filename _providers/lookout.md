---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful HTTP interface for streaming and querying mobile threat, device, OS, application, and vulnerability data from a Lookout Mobile Endpoint Security tenant. Uses OAuth 2.0 client-credentials authe
  name: Lookout Mobile Risk API v2
  slug: lookout-mobile-risk-api-v2
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.lookout.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/lookout/security/lookout-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lookout-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lookout.com/legal/responsible-disclosure
- group: company
  title: ''
  type: Website
  url: https://www.lookout.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.lookout.com/en/mobile-endpoint-security/mes-apis
- group: docs
  title: ''
  type: Documentation
  url: https://doc.lookout.com/en/mobile-endpoint-security/mes-apis
- group: docs
  title: ''
  type: APIReference
  url: https://doc.lookout.com/en/mobile-endpoint-security/mes-apis/mobile-risk-api-v2/swagger-api-documentation
- group: company
  title: ''
  type: Blog
  url: https://www.lookout.com/blog
- group: operate
  title: ''
  type: Support
  url: https://esupport.lookout.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lookout.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lookout.com/legal/privacy-notice
- group: auth
  title: ''
  type: Compliance
  url: https://www.lookout.com/legal/compliance-corner
- group: auth
  href: https://artifacts.apis.io/lookout/authentication/lookout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lookout-authentication.yml
- group: design
  href: https://artifacts.apis.io/lookout/conventions/lookout-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lookout-conventions.yml
- group: design
  href: https://artifacts.apis.io/lookout/conformance/lookout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lookout-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lookout/security/lookout-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lookout-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lookout/security/lookout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lookout-domain-security.yml
- group: design
  href: https://artifacts.apis.io/lookout/lifecycle/lookout-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lookout-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lookout/rate-limits/lookout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lookout-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/lookout/llms/lookout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lookout-llms.txt
- group: other
  href: https://artifacts.apis.io/lookout/privacy/lookout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lookout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lookout/compliance/lookout-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lookout-compliance.yml
created: '2026-07-17'
description: Lookout is an endpoint-to-cloud cybersecurity company focused on mobile threat defense and data protection. Its Mobile Endpoint Security (MES) platform detects and responds to mobile-specific threats — phishing, smishing, malicious apps, network attacks, and device compromise — across enterprise and government fleets. Lookout exposes RESTful Mobile Intelligence APIs (the Mobile Risk API v2, SSO Config API, Connector API, and PCP Threat Feed) that stream threat events, device state, and vulnerability data into SIEM, SOAR, XDR, and MDM/EMM tooling using OAuth 2.0 client credentials authentication.
image: https://www.lookout.com/images/lookout-logo.svg
layout: provider
modified: '2026-10-06'
name: Lookout
nav: Providers
network: true
overview: 'Lookout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Mobile Security, Endpoint Security, and Threat Intelligence.


  Lookout''s developer surface includes documentation, API reference, engineering blog, support, authentication, and 17 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 1
  name: Lookout Rate Limits
  slug: lookout-rate-limits
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 27.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.24
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 30.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lookout/lookout-2026-07-25T225520.png
security:
- kind: authentication
  name: Lookout Authentication
  slug: lookout-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Lookout Domain Security
  slug: lookout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lookout Vulnerability Disclosure
  slug: lookout-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Lookout Trust Center
  slug: lookout-trust-center
  summary_line: SOC 2, FedRAMP, GDPR
slug: lookout
tags:
- Company
- Cybersecurity
- Mobile Security
- Endpoint Security
- Threat Intelligence
- Mobile Threat Defense
- Data Protection
- SIEM
website: https://www.lookout.com
---
