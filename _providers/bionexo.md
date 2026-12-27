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
api_count: 2
apis:
- description: 'Partner integration API for exchanging supply-chain and procurement data (purchase quotations, orders, catalog) between customer and supplier ERP systems and the Bionexo marketplace. Documented via a '
  name: Bionexo Integration API
  slug: bionexo-integration-api
- description: Integration-environment API that receives supply-chain data pushed from partner and supplier systems into the Bionexo platform. Documented via a hosted Swagger UI; the OpenAPI definition is served beh
  name: Bionexo Data Receiving API
  slug: bionexo-data-receiving-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/bionexo/security/bionexo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bionexo-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://bionexo.com/feed/
- group: company
  title: ''
  type: Website
  url: https://bionexo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://integration-api.bionexo.com/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://integration-api.bionexo.com/index.html
- group: company
  title: ''
  type: Blog
  url: https://bionexo.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://bionexo.com/suporte-tecnico/
- group: start
  title: ''
  type: Login
  url: https://login.bionexo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bionexo.com/aviso-privacidade/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bionexo.com/termos-e-condicoes/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bionexo.com/
- group: design
  title: ''
  type: Lifecycle
  url: https://raw.githubusercontent.com/api-evangelist/bionexo/refs/heads/main/lifecycle/bionexo-lifecycle.yml
- group: auth
  title: ''
  type: DomainSecurity
  url: https://raw.githubusercontent.com/api-evangelist/bionexo/refs/heads/main/security/bionexo-domain-security.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://raw.githubusercontent.com/api-evangelist/bionexo/refs/heads/main/llms/bionexo-llms.txt
- group: other
  href: https://artifacts.apis.io/bionexo/privacy/bionexo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bionexo-privacy-policy.yml
created: '2026-07-17'
description: Bionexo is Latin America's largest B2B healthcare supply-chain technology platform, founded in 2000 in Sao Paulo, Brazil. It connects hospitals, clinics, laboratories, health-plan operators, distributors, suppliers and industry through an integrated cloud suite spanning e-procurement and marketplace, the Tasy hospital ERP, Clinica nas Nuvens clinic management, and the Brasindice drug-price reference, covering supply-chain, clinical and financial operations end to end. The platform serves more than 11,000 clients and roughly 90 million patients a year across Brazil, Argentina, Colombia and Mexico, running the largest healthcare B2B marketplace in the region. For system-to-system integration Bionexo exposes a partner Integration API documented via Swagger/OpenAPI and a Data Receiving API for EDI-style exchange of purchase quotations and supply-chain data between customer and supplier ERP systems and the Bionexo marketplace.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bionexo.png
layout: provider
modified: '2026-10-06'
name: Bionexo
nav: Providers
network: true
overview: 'Bionexo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Supply Chain, Procurement, and Marketplace.


  Bionexo''s developer surface includes documentation, API reference, engineering blog, support, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 20.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.32
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 20.3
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
screenshot: https://apis.io/screenshots/bionexo/bionexo-2026-07-25T203048.png
security:
- kind: domain-security
  name: Bionexo Domain Security
  slug: bionexo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bionexo
tags:
- Company
- Healthcare
- Supply Chain
- Procurement
- Marketplace
- eProcurement
- Hospitals
- ERP
- Latin America
- Brazil
website: https://bionexo.com/
---
