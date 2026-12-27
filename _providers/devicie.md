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
  type: Blog
  url: https://devicie.com/articles
- group: company
  title: ''
  type: BlogRSS
  url: https://devicie.com/articles/rss.xml
- group: company
  title: ''
  type: Website
  url: https://devicie.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.devicie.com/kb
- group: operate
  title: ''
  type: Support
  url: https://app.devicie.com/en/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.devicie.com/kb
- group: company
  title: ''
  type: Blog
  url: https://devicie.com/news
- group: start
  title: ''
  type: Login
  url: https://app.devicie.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devicie.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devicie.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/devicie/security/devicie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/devicie-trust-center.yml
- group: auth
  title: ''
  type: Trust
  url: https://trust.devicie.com/
- group: auth
  title: ''
  type: Compliance
  url: https://devicie.com/security-operations
- group: auth
  title: ''
  type: Security
  url: https://devicie.com/security-operations
- group: design
  href: https://artifacts.apis.io/devicie/conformance/devicie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devicie-conformance.yml
- group: agent
  href: https://artifacts.apis.io/devicie/well-known/devicie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devicie-well-known.yml
- group: auth
  href: https://artifacts.apis.io/devicie/well-known/devicie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/devicie-security.txt
- group: auth
  href: https://artifacts.apis.io/devicie/security/devicie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/devicie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/devicie/security/devicie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devicie-domain-security.yml
- group: other
  href: https://artifacts.apis.io/devicie/privacy/devicie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/devicie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/devicie/compliance/devicie-compliance.yml
  title: ''
  type: Attestations
  url: compliance/devicie-compliance.yml
created: '2026-07-17'
description: Devicie is an Intune-native device management and endpoint security platform that automates the deployment, configuration, patching, and ongoing maintenance of Microsoft Intune at scale for enterprises and managed service providers. Built natively on Microsoft Intune and vendor-agnostic across Windows, macOS, Apple iOS, and Android, Devicie handles application management and patching, tenant configuration with automated remediation, continuous compliance and audit readiness, Modern Work Vitals device visibility, and security vulnerability management. It administers customer tenants through the Microsoft Graph API via an Entra ID enterprise application rather than exposing its own public developer API. Devicie is backed by Insight Partners.
image: https://devicie.com/hubfs/Devicie-Monogram-Rebel.png
layout: provider
modified: '2026-10-06'
name: Devicie
nav: Providers
network: true
overview: 'Devicie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Device Management, Endpoint Management, and Microsoft Intune.


  Devicie''s developer surface includes engineering blog, documentation, support, and 18 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 20.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 22.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/devicie/devicie-2026-07-25T211816.png
security:
- kind: domain-security
  name: Devicie Domain Security
  slug: devicie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Devicie Vulnerability Disclosure
  slug: devicie-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Devicie Trust Center
  slug: devicie-trust-center
  summary_line: SOC 2 Type 2, SOC 3
slug: devicie
tags:
- Company
- Cybersecurity
- Device Management
- Endpoint Management
- Microsoft Intune
- Endpoint Security
- Compliance
- Patch Management
website: https://devicie.com/
---
