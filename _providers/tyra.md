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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/tyra/security/tyra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tyra.bio/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tyra.bio/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tyra.bio/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://tyra.bio/contact/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.tyra.bio/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tyra-biosciences/
- group: commercial
  href: https://artifacts.apis.io/tyra/terms/tyra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tyra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tyra/privacy/tyra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tyra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tyra/eligibility/tyra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tyra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tyra/ai-preferences/tyra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tyra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tyra/data-license/tyra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tyra-data-license.yml
created: '2026-07-17'
description: 'Tyra Biosciences is a clinical-stage biopharmaceutical company (NASDAQ: TYRA) based in Carlsbad, California, focused on developing next-generation precision medicines that address the emergence of tumor resistance and other challenges in existing treatment options. Tyra''s proprietary in-house SNAP discovery platform combines advanced protein crystallography with structure-based drug design, producing full structural "SNAPshots" of the real-world interaction between a drug and its target in as little as seven days rather than weeks to months. This rapid, sequential structural iteration lets the team refine molecular designs to angstrom-level precision and design selective inhibitors intended to deliver deeper, more durable responses for patients, including in cancers where resistance mutations block first-generation drugs. Tyra was surfaced as a portfolio company of Canaan Partners. It is a therapeutics company and does not publish a public developer API, SDK, or API documentation
  surface.'
image: https://tyra.bio/wp-content/uploads/2021/08/cropped-favicon-192x192.png
layout: provider
modified: '2026-07-21'
name: Tyra Biosciences
nav: Providers
network: true
overview: 'Tyra Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Precision Medicine, and Drug Discovery.


  Tyra Biosciences'' developer surface includes support and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tyra/tyra-2026-09-02T164655.png
security:
- kind: domain-security
  name: Tyra Biosciences Domain Security
  slug: tyra-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tyra
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Precision Medicine
- Drug Discovery
- Oncology
- Therapeutics
- Life Sciences
website: https://tyra.bio/
---
