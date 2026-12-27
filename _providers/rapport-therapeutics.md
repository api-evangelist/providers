---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/rapport-therapeutics/security/rapport-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapport-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rapportrx.com/
- group: company
  title: ''
  type: About
  url: https://www.rapportrx.com/about/
- group: operate
  title: ''
  type: Support
  url: https://www.rapportrx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rapportrx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rapportrx.com/terms-of-use/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rapportrx.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rapport-therapeutics/
- group: agent
  href: https://artifacts.apis.io/rapport-therapeutics/llms/rapport-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rapport-therapeutics-llms.txt
- group: other
  href: https://artifacts.apis.io/rapport-therapeutics/privacy/rapport-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rapport-therapeutics-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Rapport Therapeutics is a clinical-stage CNS drug developer whose product is a molecule pipeline (RAP-219 plus two discovery nAChR programs); www.rapportrx.com is a seventeen-page WordPress marketing site where every contract-discovery path — /openapi.json, /swagger.json, /api-docs, /graphql, /llms.txt and all seven /.well-known/ paths — returns 404, no api/developer/docs subdomain resolves, the RAP platform is an internal discovery capability that is never exposed, and the only machine-readable surface on the domain is the CMS's default, unadvertised /wp-json/ index describing pages and posts rather than a product API.
  evidence:
  - status: 404
    url: https://www.rapportrx.com/openapi.json
  - status: 404
    url: https://www.rapportrx.com/graphql
  - status: 404
    url: https://www.rapportrx.com/.well-known/api-catalog
  - status: 404
    url: https://www.rapportrx.com/.well-known/agent-card.json
  - status: 404
    url: https://www.rapportrx.com/llms.txt
  - status: 0
    url: https://developer.rapportrx.com/
  - status: 0
    url: https://investors.rapportrx.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Rapport Therapeutics, Inc. (Nasdaq: RAPP) is a clinical-stage biotechnology company headquartered in Boston, Massachusetts with research operations in San Diego, California, founded in 2022 and taken public in a $174 million IPO in June 2024. Rapport develops precision small-molecule medicines for central nervous system disorders using its proprietary RAP technology platform, which pairs human genetics with functional proteomics to identify receptor-associated proteins that confer neuroanatomical specificity — the goal being drugs that act only where the disease circuit lives rather than across the whole brain. Its lead clinical candidate, RAP-219, is a selective negative allosteric modulator of TARP-gamma-8-associated AMPA receptors in development for focal onset seizures, peripheral neuropathic pain and bipolar disorder, behind two discovery-stage nicotinic acetylcholine receptor programs targeting alpha-6 (chronic pain) and alpha-9-alpha-10 (hearing disorders). Rapport is
  a therapeutics developer, not a software vendor: the RAP platform is an internal discovery capability and the company publishes no developer program, no public API and no machine-readable API contract.'
image: https://www.rapportrx.com/wp-content/uploads/2023/02/rapportrx-yoast-logo.jpg
layout: provider
modified: '2026-08-26'
name: Rapport Therapeutics
nav: Providers
network: true
overview: 'Rapport Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Healthcare.


  Rapport Therapeutics'' developer surface includes support and 9 more developer resources.'
random_paper: 38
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
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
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
screenshot: https://apis.io/screenshots/rapport-therapeutics/rapport-therapeutics-2026-09-02T152858.png
security:
- kind: domain-security
  name: Rapport Therapeutics Domain Security
  slug: rapport-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rapport-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Healthcare
- Neuroscience
- Central Nervous System
- Drug Discovery
- Clinical Trials
- Epilepsy
website: https://www.rapportrx.com/
---
