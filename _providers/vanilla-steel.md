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
- group: company
  title: ''
  type: Website
  url: https://vanillasteel.com
- group: start
  title: ''
  type: Login
  url: https://app.vanillasteel.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vanillasteel.com/software/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vanillasteel.com/software/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vanilla-Steel
- group: company
  title: ''
  type: Careers
  url: https://vanillasteel.com/careers
- group: other
  title: ''
  type: Imprint
  url: https://vanillasteel.com/imprint
- group: other
  title: ''
  type: Subprocessors
  url: https://vanillasteel.com/software/subprocessors
- group: auth
  href: https://artifacts.apis.io/vanilla-steel/security/vanilla-steel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vanilla-steel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vanilla-steel/security/vanilla-steel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vanilla-steel-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vanillasteel.com/software/terms
- group: design
  href: https://artifacts.apis.io/vanilla-steel/conformance/vanilla-steel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vanilla-steel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vanilla-steel/llms/vanilla-steel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vanilla-steel-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vanilla-steel/terms/vanilla-steel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vanilla-steel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vanilla-steel/privacy/vanilla-steel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vanilla-steel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vanilla-steel/eligibility/vanilla-steel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vanilla-steel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vanilla-steel/ai-preferences/vanilla-steel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vanilla-steel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vanilla-steel/data-license/vanilla-steel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vanilla-steel-data-license.yml
created: '2026-07-17'
description: Vanilla Steel is a Berlin-based B2B steel trading platform (Vanilla Steel GmbH, backed by seedcamp) that matches European steel buyers and sellers, arranges financing, and manages logistics end-to-end, connecting 500+ European suppliers with 5,000+ buyers and sellers and returning a best offer within 48 hours from a single format-agnostic request. Its SaaS products — the RFQ Classifier Outlook add-in, the RFQ Extractor OAuth mailbox-ingestion service for Microsoft 365 and Gmail, and the Quoting App — use AI to turn inbound Requests for Quotation into structured trading workflows. Vanilla Steel publishes no public developer API.
image: https://cdn.prod.website-files.com/675269acd09605f5a8107201/6757b240ba8e952843e01281_Opengraph.png
layout: provider
modified: '2026-07-21'
name: Vanilla Steel
nav: Providers
network: true
overview: Vanilla Steel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Steel, Metals, Marketplace, and Trading.
random_paper: 9
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    base: 18.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.1
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 20.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vanilla-steel/vanilla-steel-2026-09-02T165410.png
security:
- kind: domain-security
  name: Vanilla Steel Domain Security
  slug: vanilla-steel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vanilla Steel Vulnerability Disclosure
  slug: vanilla-steel-vulnerability-disclosure
  summary_line: contact published
slug: vanilla-steel
tags:
- Company
- Steel
- Metals
- Marketplace
- Trading
- B2B
- Procurement
- RFQ
- Logistics
website: https://vanillasteel.com
---
