---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Professional ICD-10-CM coding API with database‑verified accuracy.
  name: ICD-10 Coding API
  slug: icd-10-coding-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/accurecord-io/plans/accurecord-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accurecord-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/accurecord-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://accurecord.io/trust
- group: design
  href: https://artifacts.apis.io/accurecord-io/conformance/accurecord-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accurecord-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/accurecord-io/llms/accurecord-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accurecord-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/accurecord-io/well-known/accurecord-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/accurecord-io-security.txt
- group: agent
  href: https://artifacts.apis.io/accurecord-io/well-known/accurecord-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accurecord-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/accurecord-io/hosts/accurecord-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/accurecord-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/accurecord-io/vendors/accurecord-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/accurecord-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://accurecord.io/security
- group: start
  title: ''
  type: Login
  url: https://accurecord.io/login
- group: auth
  href: https://artifacts.apis.io/accurecord-io/security/accurecord-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/accurecord-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/accurecord-io/security/accurecord-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/accurecord-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/accurecord-io/security/accurecord-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accurecord-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://accurecord.io/
- group: docs
  title: ''
  type: Documentation
  url: https://accurecord.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://accurecord.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://accurecord.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://accurecord.io/privacy
- group: commercial
  href: https://artifacts.apis.io/accurecord-io/terms/accurecord-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accurecord-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accurecord-io/privacy/accurecord-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accurecord-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accurecord-io/compliance/accurecord-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accurecord-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/accurecord-io/eligibility/accurecord-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accurecord-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/accurecord-io/ai-preferences/accurecord-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/accurecord-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/accurecord-io/data-license/accurecord-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/accurecord-io-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.accurecord.io/openapi.json
  - status: 401
    url: https://api.accurecord.io/mcp
  - status: 200
    url: https://accurecord.io/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Accurecord provides an AI‑enhanced ICD‑10‑CM coding API and coding professional platform. It offers REST endpoints for code lookup, HCC mappings, and AI‑driven coding guidance, built for medical coders and developers. The service runs on Microsoft Azure, includes HIPAA/BAA compliance, and supplies evidence‑linked coding results for clinical text and chart uploads.
image: https://accurecord.io/assets/images/og-image.png
layout: provider
modified: '2026-10-31'
name: Accurecord
nav: Providers
network: true
overview: 'Accurecord is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, and Coding.


  Accurecord''s developer surface includes documentation, pricing, and 23 more developer resources.'
plans:
- name: Accurecord Plans Pricing
  plan_count: 3
  slug: accurecord-io-plans-pricing
random_paper: 32
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 12.1
      score: 24.5
      weight: 0.15
    base: 32.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.62
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    conformance: first-party
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accurecord-io/accurecord-io-2026-12-08T090902.png
security:
- kind: domain-security
  name: Accurecord Domain Security
  slug: accurecord-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Accurecord Vulnerability Disclosure
  slug: accurecord-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Accurecord Trust Center
  slug: accurecord-io-trust-center
  summary_line: HIPAA
slug: accurecord-io
tags:
- Company
- Healthcare
- Artificial Intelligence
- Coding
website: https://accurecord.io/
---
