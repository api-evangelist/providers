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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://eclypsium.com/feed/
- group: company
  title: ''
  type: Website
  url: https://eclypsium.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eclypsium.zendesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://eclypsium.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://eclypsium.zendesk.com/
- group: company
  title: ''
  type: Blog
  url: https://eclypsium.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eclypsium
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eclypsium.com/eula/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eclypsium.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://eclypsium.com/security/
- group: auth
  href: https://artifacts.apis.io/eclypsium/security/eclypsium-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eclypsium-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/eclypsium.com/trust/wkvvasiwi3lyfjrp73kskl
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/eclypsium.com/trust/wkvvasiwi3lyfjrp73kskl
- group: auth
  href: https://artifacts.apis.io/eclypsium/security/eclypsium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eclypsium-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/eclypsium/terms/eclypsium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eclypsium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eclypsium/privacy/eclypsium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eclypsium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eclypsium/compliance/eclypsium-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eclypsium-compliance.yml
- group: other
  href: https://artifacts.apis.io/eclypsium/eligibility/eclypsium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eclypsium-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eclypsium/ai-preferences/eclypsium-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eclypsium-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eclypsium/data-license/eclypsium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eclypsium-data-license.yml
created: '2026-07-17'
description: Eclypsium is a supply-chain and infrastructure security company that delivers firmware, hardware, and low-level software assurance for enterprise and national infrastructure. Its cloud-based platform continuously scans laptops, servers, network gear, and other devices for firmware implants, rootkits, backdoors, vulnerable components, and integrity drift below the operating system, giving security teams device-level visibility, threat detection, and supply-chain risk management across the hardware and firmware lifecycle. Eclypsium integrates with SIEM, SOAR, and IT workflows and is used to defend against firmware-level attacks, enforce device integrity, and meet supply-chain security and compliance requirements. The company was surfaced as an a16z portfolio company and is profiled here in the API Evangelist network. No public self-service developer API is currently published; enrichment captured the company's security, trust, and disclosure posture.
image: https://www.google.com/s2/favicons?domain=eclypsium.com&sz=128
layout: provider
modified: '2026-10-06'
name: Eclypsium
nav: Providers
network: true
overview: 'Eclypsium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Firmware Security, and Supply Chain Security.


  Eclypsium''s developer surface includes documentation, support, engineering blog, and 17 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eclypsium/eclypsium-2026-07-25T212746.png
security:
- kind: domain-security
  name: Eclypsium Domain Security
  slug: eclypsium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Eclypsium Vulnerability Disclosure
  slug: eclypsium-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Eclypsium Trust Center
  slug: eclypsium-trust-center
  summary_line: SOC 2
slug: eclypsium
tags:
- Company
- Security
- Cybersecurity
- Firmware Security
- Supply Chain Security
- Hardware Security
- Infrastructure Security
- Endpoint Security
- Threat Detection
website: https://eclypsium.com/
---
