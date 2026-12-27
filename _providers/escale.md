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
  href: https://artifacts.apis.io/escale/security/escale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/escale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://escale.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://escale.ai/trust-center
- group: auth
  href: https://artifacts.apis.io/escale/security/escale-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/escale-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://escale.ai/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/679d467e1ba7f0477be7d60e/6a0388258890962dc07857b1_TERMOS%20DE%20USO%20DA%20PLATAFORMA%20v%2011%2005%202026.docx.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://escale.ai/portal-de-privacidade
- group: operate
  title: ''
  type: Support
  url: https://escale.ai/contato
- group: start
  title: ''
  type: Login
  url: https://plataforma.escale.com.br/signin
- group: commercial
  href: https://artifacts.apis.io/escale/terms/escale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/escale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/escale/compliance/escale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/escale-compliance.yml
- group: other
  href: https://artifacts.apis.io/escale/eligibility/escale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/escale-eligibility.yml
created: '2026-07-17'
description: Escale is a Sao Paulo-based sales technology company founded in 2013 that builds aisa, an AI sales agent trained on millions of real sales conversations. aisa automates lead qualification, objection handling, deal personalization, and sales closure across text and voice channels for enterprise brands in financial services, banking, telecommunications, automotive finance, and education. Escale manages the full customer-acquisition funnel from demand generation through closing, having processed over 7 million leads and generated more than R$2.1 billion in GMV. The company was surfaced as a portfolio company of QED Investors and added to the API Evangelist network; it publishes no public developer API, so this profile captures its corporate identity, trust/compliance posture, and legal properties rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/escale.png
layout: provider
modified: '2026-07-19'
name: Escale
nav: Providers
network: true
overview: 'Escale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Artificial Intelligence, Customer Acquisition, and Conversational AI.


  Escale''s developer surface includes support and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 17.9
      score: 12.2
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/escale/escale-2026-07-25T213615.png
security:
- kind: domain-security
  name: Escale Domain Security
  slug: escale-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Escale Trust Center
  slug: escale-trust-center
  summary_line: CSA STAR Level 1, LGPD, BACEN CMN 4.893/2021, NIST 800-61 Rev2
slug: escale
tags:
- Company
- Sales
- Artificial Intelligence
- Customer Acquisition
- Conversational AI
- Marketing
- Brazil
- Fintech
website: https://escale.ai/
---
