---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
api_count: 1
apis:
- description: The authenticated GraphQL API behind the Deepwatch Security Center console (devportal.deepwatch.com). The endpoint is an AWS AppSync GraphQL service at devportalapi.deepwatch.com/graphql/ with a realt
  name: Deepwatch Security Center API
  slug: deepwatch-security-center-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/deepwatch/security/deepwatch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deepwatch-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.deepwatch.com/
- group: company
  title: ''
  type: Blog
  url: https://www.deepwatch.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.deepwatch.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.deepwatch.com/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepwatch
- group: start
  title: ''
  type: Login
  url: https://login.deepwatch.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.deepwatch.com/tscs-2025-2
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deepwatch.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.deepwatch.com/trust/
- group: auth
  title: ''
  type: Security
  url: https://www.deepwatch.com/trust/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deepwatch.com/
- group: operate
  title: ''
  type: SLA
  url: https://legal.deepwatch.com/sla-102025
- group: company
  title: ''
  type: Partners
  url: https://www.deepwatch.com/technology-partners/
- group: agent
  href: https://artifacts.apis.io/deepwatch/llms/deepwatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepwatch-llms.txt
- group: agent
  href: https://artifacts.apis.io/deepwatch/well-known/deepwatch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepwatch-well-known.yml
- group: other
  href: https://artifacts.apis.io/deepwatch/well-known/deepwatch-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/deepwatch-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/deepwatch/authentication/deepwatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepwatch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deepwatch/scopes/deepwatch-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/deepwatch-scopes.yml
- group: design
  href: https://artifacts.apis.io/deepwatch/conventions/deepwatch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deepwatch-conventions.yml
- group: design
  href: https://artifacts.apis.io/deepwatch/conformance/deepwatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepwatch-conformance.yml
- group: design
  href: https://artifacts.apis.io/deepwatch/lifecycle/deepwatch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deepwatch-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/deepwatch/security/deepwatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepwatch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deepwatch/security/deepwatch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deepwatch-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/deepwatch/terms/deepwatch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deepwatch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deepwatch/privacy/deepwatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deepwatch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deepwatch/compliance/deepwatch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/deepwatch-compliance.yml
- group: other
  href: https://artifacts.apis.io/deepwatch/eligibility/deepwatch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deepwatch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deepwatch/ai-preferences/deepwatch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deepwatch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deepwatch/data-license/deepwatch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deepwatch-data-license.yml
created: '2026-08-01'
description: 'Deepwatch is a US managed security services provider delivering AI-native managed detection and response (MDR) governed by human security experts. Its Guardian platform and Security Center console aggregate and correlate telemetry from a customer''s existing SIEM, EDR, cloud, identity, network and vulnerability tooling — Splunk, CrowdStrike Falcon Next-Gen SIEM, Microsoft Sentinel, Google SecOps, SentinelOne, Microsoft Defender, Carbon Black, Okta, Entra ID, Tenable, Qualys, Wiz, Palo Alto and Fortinet among them — rather than requiring a rip-and-replace. Services span MDR, managed endpoint detection and response, continuous threat exposure management, vulnerability management, managed firewall, dark web monitoring and active response, with the NEXA agentic-AI ecosystem layered across detection, investigation and response. Deepwatch publishes contractual service-level commitments (99.9% platform uptime, 10-minute critical MTTD), a SafeBase trust center and an llms.txt, but
  exposes no public API documentation: the customer-facing surface is an authenticated GraphQL API behind the Security Center console.'
image: https://www.deepwatch.com/wp-content/uploads/cropped-DeepWatch-Guardian-Orange-192x192.png
layout: provider
modified: '2026-08-01'
name: Deepwatch
nav: Providers
network: true
overview: 'Deepwatch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Managed Detection and Response, Security Operations, and Threat Intelligence.


  Deepwatch''s developer surface includes engineering blog, support, authentication, and 27 more developer resources.'
random_paper: 29
scopes:
- name: Deepwatch Scopes
  scope_count: 7
  slug: deepwatch-scopes
  summary_line: 7 scopes · authorizationCode/implicit/deviceCode
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 29.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.09
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 34.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deepwatch/deepwatch-2026-08-07T164239.png
security:
- kind: authentication
  name: Deepwatch Authentication
  slug: deepwatch-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Deepwatch Domain Security
  slug: deepwatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deepwatch Vulnerability Disclosure
  slug: deepwatch-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Deepwatch Trust Center
  slug: deepwatch-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2022, ISO/IEC 42001:2023, PCI DSS
slug: deepwatch
tags:
- Company
- Cybersecurity
- Managed Detection and Response
- Security Operations
- Threat Intelligence
- Vulnerability Management
- Managed Security Services
- AI Agents
website: https://www.deepwatch.com/
---
