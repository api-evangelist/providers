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
  type: Blog
  url: https://www.certivity.io/blog
- group: auth
  href: https://artifacts.apis.io/certivity/security/certivity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certivity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.certivity.io/
- group: company
  title: ''
  type: About
  url: https://www.certivity.io/about-certivity
- group: other
  title: ''
  type: Platform
  url: https://www.certivity.io/platform
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.certivity.io/gtc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.certivity.io/privacy-policy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.certivity.io/legal-notice
- group: auth
  title: ''
  type: Compliance
  url: https://www.certivity.io/security-privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.eu.vanta.com/certivity.io/trust/pkx4wh20u4knxug68uj22
- group: design
  href: https://artifacts.apis.io/certivity/conformance/certivity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/certivity-conformance.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/certivity
- group: commercial
  href: https://artifacts.apis.io/certivity/terms/certivity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/certivity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/certivity/privacy/certivity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/certivity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/certivity/compliance/certivity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/certivity-compliance.yml
- group: other
  href: https://artifacts.apis.io/certivity/eligibility/certivity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/certivity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/certivity/ai-preferences/certivity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/certivity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/certivity/data-license/certivity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/certivity-data-license.yml
created: '2026-07-17'
description: Certivity is a Munich-based RegTech company, founded in 2021, that operates an AI-native regulatory intelligence platform for regulated industries such as automotive, aerospace, and connected vehicles. Its product, Certivity Core, turns complex regulations, standards, and internal documents into structured, machine-readable, engineering-ready requirements with full traceability and real-time monitoring of legal changes across 50+ jurisdictions. The platform digitizes and structures regulatory content from publishers such as ISO, IEC, CEN, CENELEC, ASTM, UL, and SAE using a proprietary ingestion pipeline and a regulatory knowledge graph, and integrates directly into engineering workflows (including Jama Connect) via an official API. Backed by Earlybird, High-Tech Gruenderfonds, UVC Partners, and Almaz Capital, Certivity added to the API Evangelist network as a company profile and enrichment lead.
image: https://cms.certivity.io/assets/image-assets/certivity-logo.svg
layout: provider
modified: '2026-10-06'
name: Certivity
nav: Providers
network: true
overview: 'Certivity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, RegTech, Compliance, Regulatory Intelligence, and Automotive.


  Certivity''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 14.6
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/certivity/certivity-2026-07-25T205010.png
security:
- kind: domain-security
  name: Certivity Domain Security
  slug: certivity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Certivity Trust Center
  slug: certivity-trust-center
  summary_line: ISO/IEC 27001:2024, TISAX, GDPR
slug: certivity
tags:
- Company
- RegTech
- Compliance
- Regulatory Intelligence
- Automotive
- Homologation
- Engineering
- Standards
- Knowledge Graph
- Artificial Intelligence
website: https://www.certivity.io/
---
