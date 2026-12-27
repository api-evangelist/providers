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
  url: https://newcore.com
- group: company
  title: ''
  type: Blog
  url: https://newcore.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newcore.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newcore.com/legal/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.newcore.com/
- group: auth
  title: Compliance program (SOC 2 Type II, CSA STAR L1, GDPR, CCPA)
  type: Compliance
  url: https://trust.newcore.com/
- group: auth
  title: Security contact / disclosure
  type: Security
  url: https://trust.newcore.com/
- group: auth
  href: https://artifacts.apis.io/newcore/security/newcore-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/newcore-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/newcore/security/newcore-trust-center.yml
  title: Compliance program artifact
  type: Compliance
  url: security/newcore-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/newcore/security/newcore-vulnerability-disclosure.yml
  title: Security contact / disclosure
  type: VulnerabilityDisclosure
  url: security/newcore-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/newcore/security/newcore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newcore-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/newcore/terms/newcore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newcore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newcore/privacy/newcore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newcore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newcore/compliance/newcore-compliance.yml
  title: ''
  type: Attestations
  url: compliance/newcore-compliance.yml
- group: other
  href: https://artifacts.apis.io/newcore/eligibility/newcore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newcore-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/newcore/ai-preferences/newcore-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/newcore-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/newcore/data-license/newcore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newcore-data-license.yml
created: '2026-07-17'
description: NewCore is an enterprise identity-security company building an identity platform that governs both human and AI-agent identities across the enterprise. Its three pillars are Identity Discovery (continuously discovering and mapping every identity across directories, PAM, shadow systems, and AI infrastructure), Identity Security (breach prevention through phishing-resistant authentication and device-bound sessions that cannot be stolen or replayed), and Human + AI Agent Governance (minimum-access provisioning, full lifecycle management, and support for ephemeral agentic workloads). NewCore is backed by Index Ventures. It sells to enterprises via demo request and publishes a trust center (SOC 2 Type II, CSA STAR Level 1, GDPR, CCPA) but does not currently expose a public developer API, SDKs, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newcore.png
layout: provider
modified: '2026-07-20'
name: NewCore
nav: Providers
network: true
overview: 'NewCore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity, Identity and Access Management, and Authentication.


  NewCore''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 18.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newcore/newcore-2026-08-07T185057.png
security:
- kind: domain-security
  name: NewCore Domain Security
  slug: newcore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NewCore Vulnerability Disclosure
  slug: newcore-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: NewCore Trust Center
  slug: newcore-trust-center
  summary_line: SOC 2 Type II, CSA STAR Level 1, GDPR, CCPA
slug: newcore
tags:
- Company
- Security
- Identity
- Identity and Access Management
- Authentication
- AI Agents
- Governance
- Zero Trust
website: https://newcore.com
---
