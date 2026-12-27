---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/brickanta/plans/brickanta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brickanta-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/brickanta/security/brickanta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brickanta-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.brickanta.com/
- group: auth
  href: https://artifacts.apis.io/brickanta/security/brickanta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brickanta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brickanta.com
- group: other
  title: ''
  type: Product
  url: https://www.brickanta.com/product
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brickanta.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.brickanta.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.app.brickanta.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brickanta.com/terms.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brickanta.com/privacy.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brickanta/
- group: commercial
  href: https://artifacts.apis.io/brickanta/terms/brickanta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brickanta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brickanta/privacy/brickanta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brickanta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brickanta/compliance/brickanta-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brickanta-compliance.yml
- group: other
  href: https://artifacts.apis.io/brickanta/eligibility/brickanta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brickanta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brickanta/ai-preferences/brickanta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brickanta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brickanta/data-license/brickanta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brickanta-data-license.yml
created: '2026-07-17'
description: Brickanta is a Stockholm-based agentic AI platform built for the construction industry, deploying specialized AI agents to automate pre-construction and project workflows including bid analysis, cost estimation, procurement package generation, document and contract review, compliance, and quality assurance. The platform reads drawings, specs, and contracts to surface risks and gaps, turns raw RFPs into discipline-specific procurement packages, and builds a searchable knowledge base from every finished project. Brickanta raised an $8M seed round led by Northzone in early 2026 and serves construction teams across eleven countries. The company exposes a customer application and a public trust portal but does not currently publish a public developer API, SDKs, or API reference; this profile captures its identity and security posture.
image: https://framerusercontent.com/assets/i97GNkk72qJwvpa69B7UkCPbnZU.jpg
layout: provider
modified: '2026-07-18'
name: Brickanta
nav: Providers
network: true
overview: 'Brickanta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Artificial Intelligence, Construction, and AI Agents.


  Brickanta''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Brickanta Plans Pricing
  plan_count: 2
  slug: brickanta-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 22.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brickanta/brickanta-2026-10-11T102604.png
security:
- kind: domain-security
  name: Brickanta Domain Security
  slug: brickanta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Brickanta Trust Center
  slug: brickanta-trust-center
  summary_line: ISO 27001, GDPR, EU AI Act
slug: brickanta
tags:
- Company
- Enterprise
- Artificial Intelligence
- Construction
- AI Agents
- Procurement
- Compliance
website: https://www.brickanta.com
---
