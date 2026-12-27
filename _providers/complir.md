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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/complir/security/complir-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/complir-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/complir/well-known/complir-security.txt
  title: ''
  type: Security
  url: well-known/complir-security.txt
- group: auth
  href: https://artifacts.apis.io/complir/security/complir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.complir.io
- group: start
  title: ''
  type: Login
  url: https://app.complir.io/
- group: operate
  title: ''
  type: Support
  url: https://www.complir.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.complir.io/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.complir.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.complir.io/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/complir
- group: operate
  title: ''
  type: StatusPage
  url: https://complir.statuspage.io
- group: auth
  href: https://artifacts.apis.io/complir/well-known/complir-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/complir-security.txt
- group: agent
  href: https://artifacts.apis.io/complir/well-known/complir-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/complir-well-known.yml
- group: agent
  href: https://artifacts.apis.io/complir/llms/complir-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/complir-llms.txt
- group: commercial
  href: https://artifacts.apis.io/complir/terms/complir-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complir-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complir/privacy/complir-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complir-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complir/eligibility/complir-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/complir-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/complir/ai-preferences/complir-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/complir-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/complir/data-license/complir-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/complir-data-license.yml
created: '2026-07-17'
description: Complir is the AI infrastructure for product compliance, described by the company as "Vanta for physical products." Its AI agents map product data, analyse compliance risks, generate audit-ready documentation, and track regulatory changes across every market a brand sells in - covering GPSR, ESPR, EPR, REACH, RoHS, PPWR, EUDR, CE/UKCA marking, Digital Product Passports and 100+ other frameworks across 40+ markets. The platform maps each SKU to its regulatory requirements, produces translations, labels, warnings, declarations of conformity and technical files, verifies marketing claims, and offers native Adobe Illustrator/InDesign plugins plus a natural language interface for querying compliance data. Founded in 2024 (Gustav Bang, Marc Kaa Brejner, Tine Kuhnel) and part of Y Combinator's Spring 2026 batch, Complir monitors 100,000+ products for international retailers including Flying Tiger Copenhagen, Konges Sloejd, Matas and COOP.
image: https://www.complir.io/videos/hero-poster.jpg
layout: provider
modified: '2026-07-18'
name: Complir
nav: Providers
network: true
overview: 'Complir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, RegTech, Product Compliance, and Retail.


  Complir''s developer surface includes support, engineering blog, and 17 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/complir/complir-2026-07-25T210152.png
security:
- kind: domain-security
  name: Complir Domain Security
  slug: complir-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Complir Vulnerability Disclosure
  slug: complir-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: complir
tags:
- Company
- Compliance
- RegTech
- Product Compliance
- Retail
- Artificial Intelligence
- Sustainability
- ESG
website: https://www.complir.io
---
