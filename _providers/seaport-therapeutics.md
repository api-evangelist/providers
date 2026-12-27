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
- group: company
  title: ''
  type: BlogRSS
  url: https://seaporttx.com/feed/
- group: auth
  href: https://artifacts.apis.io/seaport-therapeutics/security/seaport-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seaport-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seaporttx.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seaporttx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seaporttx.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/seaport-therapeutics/terms/seaport-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seaport-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seaport-therapeutics/privacy/seaport-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seaport-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seaport-therapeutics/eligibility/seaport-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seaport-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/seaport-therapeutics/data-license/seaport-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seaport-therapeutics-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Seaport Therapeutics is a clinical-stage neuropsychiatric drug developer whose product is the Glyph oral-prodrug platform, not software; seaporttx.com is a corporate WordPress site that returns a real 404 on every OpenAPI, GraphQL, llms.txt and /.well-known/ path, and its only machine-readable document is the WordPress core /wp-json/ discovery index that ships with the CMS.
  evidence:
  - status: 404
    url: https://seaporttx.com/openapi.json
  - status: 404
    url: https://seaporttx.com/llms.txt
  - status: 404
    url: https://seaporttx.com/.well-known/agent-card.json
  - status: 200
    url: https://seaporttx.com/wp-json/
  - status: 0
    url: https://investors.seaporttx.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Seaport Therapeutics is a Boston-based clinical-stage biopharmaceutical company developing new medicines for patients with depression, anxiety and other neuropsychiatric disorders. Its proprietary Glyph platform — licensed from the Porter Research Group at Monash University — applies lymphatic-targeting oral prodrug chemistry so that more medicine reaches the bloodstream and brain while bypassing first-pass liver metabolism and reducing side effects. The clinical pipeline includes GlyphAllo (SPT-300), an oral allopregnanolone prodrug in Phase 2 for major depressive disorder; GlyphAgo (SPT-320), an oral agomelatine prodrug in Phase 2 for generalized anxiety disorder; and Glyph2BLSD (SPT-348), a pre-clinical non-hallucinogenic 2-bromo-LSD neuroplastogen. Seaport publishes no public API, developer portal, SDK or machine-readable specification; its public web surface is a corporate WordPress site plus a hosted investor-relations subdomain.
image: https://seaporttx.com/wp-content/uploads/2023/11/seaport_logo.png
layout: provider
modified: '2026-10-06'
name: Seaport Therapeutics
nav: Providers
network: true
overview: Seaport Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Clinical Trials.
random_paper: 28
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.1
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
screenshot: https://apis.io/screenshots/seaport-therapeutics/seaport-therapeutics-2026-09-02T154634.png
security:
- kind: domain-security
  name: Seaport Therapeutics Domain Security
  slug: seaport-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seaport-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Clinical Trials
- Neuroscience
- Drug Delivery
website: https://seaporttx.com/
---
