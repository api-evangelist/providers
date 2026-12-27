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
  type: Website
  url: https://cybervadis.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://cybervadis.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.cybervadis.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.cybervadis.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cybervadis.com/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://help.cybervadis.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.cybervadis.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cybervadis.com/
- group: design
  href: https://artifacts.apis.io/cybervadis/lifecycle/cybervadis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cybervadis-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cybervadis/security/cybervadis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cybervadis-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cybervadis.com/about-us/trust-center
- group: auth
  title: ''
  type: Security
  url: https://cybervadis.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/cybervadis/security/cybervadis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cybervadis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cybervadis/well-known/cybervadis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cybervadis-security.txt
- group: agent
  href: https://artifacts.apis.io/cybervadis/well-known/cybervadis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cybervadis-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cybervadis/security/cybervadis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybervadis-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cybervadis/terms/cybervadis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cybervadis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cybervadis/privacy/cybervadis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cybervadis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cybervadis/compliance/cybervadis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cybervadis-compliance.yml
- group: other
  href: https://artifacts.apis.io/cybervadis/eligibility/cybervadis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cybervadis-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cybervadis/data-license/cybervadis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cybervadis-data-license.yml
created: '2026-07-17'
description: CyberVadis is a Third-Party Cyber Risk Management (TPCRM) platform that runs evidence-based cybersecurity assessments of vendors and suppliers at scale. Its assessment methodology maps to global frameworks and standards including NIST, ISO 27001, DORA, NIS2 and GDPR, producing standardized security ratings, prioritized improvement plans, and continuous monitoring with external attack surface management (EASM). CyberVadis pairs a managed assessment service with a self-service platform offering SSO, unlimited users, and API/GRC integrations (for example ServiceNow) so organizations can embed third-party risk workflows into existing systems. Part of the EcoVadis group and backed by Partech. The platform exposes an enterprise, contract-gated API (a monitored "API Integrations" component on its public status page) but publishes no open developer portal, OpenAPI, or SDK.
image: https://assets.cybervadis.com/strapi/assets/meta_image_by_default_5c51d0a0d5.png
layout: provider
modified: '2026-07-18'
name: CyberVadis
nav: Providers
network: true
overview: 'CyberVadis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Third-Party Risk Management, Security Ratings, and Governance Risk Compliance.


  CyberVadis'' developer surface includes pricing, support, and 19 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 16.7
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cybervadis/cybervadis-2026-07-25T211031.png
security:
- kind: domain-security
  name: CyberVadis Domain Security
  slug: cybervadis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CyberVadis Vulnerability Disclosure
  slug: cybervadis-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CyberVadis Trust Center
  slug: cybervadis-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27701, ISO/IEC 27018, SOC 1, SOC 2, GDPR
slug: cybervadis
tags:
- Company
- Cybersecurity
- Third-Party Risk Management
- Security Ratings
- Governance Risk Compliance
- Infrastructure Saas
website: https://cybervadis.com/
---
