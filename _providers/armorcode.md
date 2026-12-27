---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ArmorCode's REST API for programmatic access to findings, integrations, and remediation workflows across the unified exposure-management platform. Secured with bearer API tokens provisioned from the A
  name: ArmorCode API
  slug: armorcode-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.armorcode.com/
- group: start
  title: ''
  type: Portal
  url: https://app.armorcode.com/
- group: start
  title: ''
  type: Login
  url: https://app.armorcode.com/#/login
- group: company
  title: ''
  type: Blog
  url: https://www.armorcode.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.armorcode.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.armorcode.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.armorcode.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.armorcode.com/
- group: auth
  title: ''
  type: Security
  url: https://www.armorcode.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.armorcode.com/security
- group: auth
  href: https://artifacts.apis.io/armorcode/security/armorcode-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/armorcode-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/armorcode/security/armorcode-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/armorcode-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/armorcode/security/armorcode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armorcode-domain-security.yml
- group: design
  href: https://artifacts.apis.io/armorcode/conformance/armorcode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/armorcode-conformance.yml
- group: auth
  href: https://artifacts.apis.io/armorcode/authentication/armorcode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/armorcode-authentication.yml
- group: design
  href: https://artifacts.apis.io/armorcode/lifecycle/armorcode-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/armorcode-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/armorcode/llms/armorcode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armorcode-llms.txt
- group: commercial
  href: https://artifacts.apis.io/armorcode/terms/armorcode-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/armorcode-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/armorcode/privacy/armorcode-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/armorcode-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/armorcode/compliance/armorcode-compliance.yml
  title: ''
  type: Attestations
  url: compliance/armorcode-compliance.yml
- group: other
  href: https://artifacts.apis.io/armorcode/eligibility/armorcode-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/armorcode-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/armorcode/ai-preferences/armorcode-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/armorcode-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/armorcode/data-license/armorcode-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/armorcode-data-license.yml
created: '2026-07-17'
description: ArmorCode is a unified exposure and application security posture management (ASPM) platform that consolidates vulnerability and security findings from 350+ security tools and scanners into a single control plane. It uses a Context Risk Graph and agentic AI workflows (Anya agents) to prioritize risk and automate remediation across application, cloud, software supply-chain, and AI security. ArmorCode exposes a REST API on app.armorcode.com (US) and eu.armorcode.com (EU) for programmatic access to findings, integrations, and remediation workflows, secured with bearer API tokens. Originally surfaced as a Sierra Ventures portfolio company and enriched here from ArmorCode's public developer and trust surfaces.
image: https://www.armorcode.com/wp-content/uploads/2025/11/ArmorCode_default-thumb_R2_updated-11-11-25.png
layout: provider
modified: '2026-07-18'
name: ArmorCode
nav: Providers
network: true
overview: 'ArmorCode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, Vulnerability Management, and ASPM.


  ArmorCode''s developer surface includes developer portal, engineering blog, support, authentication, and 19 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 29.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 54.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 32.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/armorcode/armorcode-2026-07-25T201224.png
security:
- kind: authentication
  name: ArmorCode Authentication
  slug: armorcode-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ArmorCode Domain Security
  slug: armorcode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ArmorCode Vulnerability Disclosure
  slug: armorcode-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: ArmorCode Trust Center
  slug: armorcode-trust-center
  summary_line: SOC 2 Type 2
slug: armorcode
tags:
- Company
- Security
- Application Security
- Vulnerability Management
- ASPM
- Exposure Management
- DevSecOps
- Compliance
website: https://www.armorcode.com/
---
