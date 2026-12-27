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
  type: Website
  url: https://www.arvinas.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arvinas.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arvinas.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/arvinas/security/arvinas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arvinas-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/arvinas/terms/arvinas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arvinas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arvinas/privacy/arvinas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arvinas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arvinas/eligibility/arvinas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arvinas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arvinas/ai-preferences/arvinas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arvinas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arvinas/data-license/arvinas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arvinas-data-license.yml
created: '2026-07-17'
description: 'Arvinas is a clinical-stage biopharmaceutical company (NASDAQ: ARVN) headquartered in New Haven, Connecticut, developing targeted protein degradation therapeutics using its proprietary PROTAC (proteolysis targeting chimera) Discovery Engine. PROTAC molecules are heterobifunctional protein degraders that harness the body''s natural protein-disposal system to eliminate disease-causing proteins rather than merely inhibiting them, with a therapeutic focus on oncology and neurology. Arvinas developed the first FDA-approved PROTAC protein degrader, VEPPANU (vepdegestrant). The company was founded on research from Yale University and maintains research partnerships across the industry. This profile was surfaced as a portfolio company of Canaan Partners and added to the API Evangelist network; Arvinas is a life-sciences company and does not publish a public developer API surface.'
image: https://arvinas.b-cdn.net/wp-content/uploads/2024/10/OG_Logo.jpg
layout: provider
modified: '2026-07-18'
name: Arvinas
nav: Providers
network: true
overview: Arvinas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Protein Degradation, and PROTAC.
random_paper: 36
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 9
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
  previous_composite: 10.6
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
screenshot: https://apis.io/screenshots/arvinas/arvinas-2026-07-25T201346.png
security:
- kind: domain-security
  name: Arvinas Domain Security
  slug: arvinas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arvinas
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Protein Degradation
- PROTAC
- Oncology
- Neurology
- Life Sciences
- Drug Discovery
website: https://www.arvinas.com/
---
