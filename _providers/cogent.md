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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cogent/security/cogent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cogent-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cogent/security/cogent-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cogent-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cogent.security/
- group: company
  title: ''
  type: Website
  url: https://www.cogent.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cogent.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.cogent.com/platform/cogent-community
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cogent.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cogent.com/legal/terms
- group: commercial
  href: https://artifacts.apis.io/cogent/terms/cogent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cogent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cogent/privacy/cogent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cogent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cogent/eligibility/cogent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cogent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cogent/ai-preferences/cogent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cogent-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cogent/data-license/cogent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cogent-data-license.yml
created: '2026-07-17'
description: 'Cogent Security is an AI-driven vulnerability management platform whose AI agents discover, assess, remediate, and report on software vulnerabilities at machine speed, before attackers can exploit them. The platform spans the CTEM (Continuous Threat Exposure Management) lifecycle: Discover identifies vulnerable software quickly after disclosures, Assess risk-scores and prioritizes remediation, Remediate applies automated and assisted fixes, and Report produces evidence-backed documentation of risk reduction. It is powered by the Cogent AI Engine and Cogent Research with published safety guardrails and defined autonomy levels. Cogent is a venture-backed security company (Bain Capital Ventures, Greylock). Cogent publishes no public developer API, documentation, or SDKs at this time; this profile captures its public web, security, and trust surface for the API Evangelist network.'
image: https://framerusercontent.com/images/Z4XHhprIzu14c3YRO991hAjqDpg.png
layout: provider
modified: '2026-07-18'
name: Cogent
nav: Providers
network: true
overview: 'Cogent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Vulnerability Management, CTEM, and Exposure Management.


  Cogent''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cogent/cogent-2026-07-25T210002.png
security:
- kind: domain-security
  name: Cogent Domain Security
  slug: cogent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cogent Trust Center
  slug: cogent-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, NIST AI RMF
slug: cogent
tags:
- Company
- Security
- Vulnerability Management
- CTEM
- Exposure Management
- AI Agents
- Cybersecurity
- Remediation
website: https://www.cogent.com/
---
