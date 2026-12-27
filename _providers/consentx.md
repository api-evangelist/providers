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
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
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
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ConsentX provides a JavaScript embed API for consent banners; no REST endpoints or OpenAPI spec were found.
  name: ConsentX API
  slug: consentx-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/consentx/plans/consentx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/consentx-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.consentx.io/trust
- group: design
  href: https://artifacts.apis.io/consentx/conformance/consentx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/consentx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/consentx/llms/consentx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/consentx-llms.txt
- group: auth
  href: https://artifacts.apis.io/consentx/well-known/consentx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/consentx-security.txt
- group: agent
  href: https://artifacts.apis.io/consentx/well-known/consentx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/consentx-well-known.yml
- group: other
  href: https://artifacts.apis.io/consentx/hosts/consentx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/consentx-hosts.yml
- group: other
  href: https://artifacts.apis.io/consentx/vendors/consentx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/consentx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.consentx.io/terms
- group: auth
  title: ''
  type: Security
  url: https://www.consentx.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.consentx.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.consentx.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.consentx.io/solutions/media
- group: start
  title: ''
  type: Login
  url: https://app.consentx.io/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.consentx.io/blog
- group: auth
  href: https://artifacts.apis.io/consentx/security/consentx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/consentx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/consentx/security/consentx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/consentx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/consentx/security/consentx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consentx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.consentx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.consentx.io/integrations
- group: commercial
  href: https://artifacts.apis.io/consentx/terms/consentx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/consentx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/consentx/privacy/consentx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/consentx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/consentx/eligibility/consentx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/consentx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/consentx/ai-preferences/consentx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/consentx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/consentx/data-license/consentx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/consentx-data-license.yml
coverage:
  detail: Documentation pages are JavaScript-rendered and provide only an embed script, no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.consentx.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-02'
description: ConsentX provides a consent management platform (CMP) that helps websites comply with privacy regulations such as GDPR, CCPA, DPDPA, LGPD, and others. It offers cookie consent banners, prior‑script blocking, consent records, audit evidence, region‑rule engine, and integrations with Google Consent Mode, Global Privacy Control, and AI‑driven privacy scanning. The platform includes tools for data residency, DSAR handling, and a suite of compliance features across multiple jurisdictions.
image: https://www.consentx.io/api/og?title=ConsentX%3A+consent+management+platform+for+GDPR%2C+CCPA+and+DPDPA
layout: provider
modified: '2026-10-02'
name: ConsentX
nav: Providers
network: true
overview: 'ConsentX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CMP, GDPR, CCPA, and Privacy.


  ConsentX''s developer surface includes pricing, engineering blog, documentation, and 22 more developer resources.'
plans:
- name: ConsentX Plans Pricing
  plan_count: 4
  slug: consentx-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 31.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.7
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 9.5
  previous_composite: 33.7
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
screenshot: https://apis.io/screenshots/consentx/consentx-2026-10-11T103225.png
security:
- kind: domain-security
  name: ConsentX Domain Security
  slug: consentx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ConsentX Vulnerability Disclosure
  slug: consentx-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ConsentX Trust Center
  slug: consentx-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: consentx
tags:
- Company
- CMP
- GDPR
- CCPA
- Privacy
- Consent Management
website: https://www.consentx.io/
---
