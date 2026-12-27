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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://latigobio.com/news/
- group: auth
  href: https://artifacts.apis.io/latigo-bio/security/latigo-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latigo-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latigobio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latigobio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latigobio.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/latigo-bio/terms/latigo-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latigo-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latigo-bio/privacy/latigo-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latigo-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latigo-bio/eligibility/latigo-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latigo-bio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/latigo-bio/data-license/latigo-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/latigo-bio-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: 'Latigo Biotherapeutics is a clinical-stage drug developer whose product is a molecule (oral NaV1.8 inhibitors LTG-001/LTG-321), not software — it runs no developer program: api., developer., docs., dev., portal., app. and data.latigobio.com are all NXDOMAIN, github.com/latigobio and /LatigoBiotherapeutics 404, and the corporate site itself sits behind a SiteGround robot challenge that answers HTTP 202 with an identical challenge shell to every path, including all eight /.well-known/* probes.'
  evidence:
  - status: 202
    url: https://latigobio.com/openapi.json
  - status: 202
    url: https://latigobio.com/.well-known/agent-card.json
  - status: 404
    url: https://github.com/latigobio
  - status: 404
    url: https://registry.npmjs.org/latigobio
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Latigo Biotherapeutics, Inc. ("Latigo Bio") is a clinical-stage biotechnology company headquartered in Thousand Oaks, California, developing novel non-opioid medicines for acute and chronic pain. Its lead candidates LTG-001 and LTG-321 are oral NaV1.8 sodium-channel inhibitors targeting pain at its peripheral source without the addiction risk of opioids; LTG-001 holds FDA Fast Track designation and reported positive Phase 2b results in post-abdominoplasty acute pain, published in the New England Journal of Medicine in July 2026. The company was founded on human-genetics-validated targets and uses in-house AI/ML and structure-based drug design to optimize potency and selectivity. It debuted in 2024 with a $135M Series A and closed a $150M Series B in March 2025, backed by Westlake Village BioPartners, 5AM Ventures, Foresite Capital and Corner Ventures. Latigo is a therapeutics developer, not a software vendor: it publishes no public API, developer portal, SDK or machine-readable
  specification.'
layout: provider
modified: '2026-10-06'
name: Latigo Bio
nav: Providers
network: true
overview: 'Latigo Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Drug Discovery.


  Latigo Bio''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latigo-bio/latigo-bio-2026-09-02T150217.png
security:
- kind: domain-security
  name: Latigo Bio Domain Security
  slug: latigo-bio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: latigo-bio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Drug Discovery
- Clinical Trials
- Healthcare
- Pain Management
- Therapeutics
website: https://latigobio.com/
---
