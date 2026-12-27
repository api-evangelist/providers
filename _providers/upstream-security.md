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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/upstream-security/security/upstream-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/upstream-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/upstream-security/security/upstream-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upstream-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upstream.auto/
- group: company
  title: ''
  type: Blog
  url: https://upstream.auto/blog/
- group: operate
  title: ''
  type: Support
  url: https://upstreamsecurity.atlassian.net/servicedesk/customer/portal/2
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upstream.auto/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upstream.auto/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://upstream.auto/upstreams-vulnerability-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/upstream-security/security/upstream-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upstream-security-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Compliance
  url: https://upstream.auto/security-compliance/
- group: design
  href: https://artifacts.apis.io/upstream-security/conformance/upstream-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upstream-security-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upstream-security/llms/upstream-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upstream-security-llms.txt
- group: commercial
  href: https://artifacts.apis.io/upstream-security/terms/upstream-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upstream-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upstream-security/privacy/upstream-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upstream-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upstream-security/compliance/upstream-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/upstream-security-compliance.yml
- group: other
  href: https://artifacts.apis.io/upstream-security/eligibility/upstream-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upstream-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/upstream-security/ai-preferences/upstream-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/upstream-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/upstream-security/data-license/upstream-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upstream-security-data-license.yml
created: '2026-07-17'
description: Upstream Security is a cloud-based automotive and smart-mobility cybersecurity company. Its purpose-built vehicle data platform delivers Cyber XDR detection and response for connected vehicles, runtime AI and API security, proactive quality detection, and advanced analytics, alongside AutoThreat PRO threat intelligence and Vehicle Security Operations Center (vSOC) services for OEMs, Tier 1 and 2 suppliers, fleets, insurers, EV charging, and mobility IoT operators. Upstream publishes no public developer portal or API; the platform is sold as enterprise SaaS with demo-based onboarding.
image: https://upstream.auto/wp-content/uploads/2024/06/Untitled-design-14.png
layout: provider
modified: '2026-07-21'
name: Upstream Security
nav: Providers
network: true
overview: 'Upstream Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Automotive, and Connected Vehicles.


  Upstream Security''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.5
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
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upstream-security/upstream-security-2026-10-11T195027.png
security:
- kind: domain-security
  name: Upstream Security Domain Security
  slug: upstream-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Upstream Security Vulnerability Disclosure
  slug: upstream-security-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Upstream Security Trust Center
  slug: upstream-security-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO 9001:2015, ISO 14001:2015, TISAX, GDPR, EU-U.S. Data Privacy Framework
slug: upstream-security
tags:
- Company
- Security
- Cybersecurity
- Automotive
- Connected Vehicles
- Mobility
- IoT
- Threat Intelligence
website: https://upstream.auto/
---
