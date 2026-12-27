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
  href: https://artifacts.apis.io/terremoto-biosciences/security/terremoto-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terremoto-biosciences-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/terremoto-biosciences/llms/terremoto-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terremoto-biosciences-llms.txt
- group: company
  title: ''
  type: Website
  url: https://terremotobio.com/
- group: company
  title: ''
  type: About
  url: https://terremotobio.com/about/
- group: company
  title: ''
  type: Blog
  url: https://terremotobio.com/news/
- group: operate
  title: ''
  type: Support
  url: https://terremotobio.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terremotobio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terremotobio.com/privacy/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/terremoto-biosciences/terms/terremoto-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terremoto-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terremoto-biosciences/privacy/terremoto-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terremoto-biosciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terremoto-biosciences/eligibility/terremoto-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terremoto-biosciences-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/terremoto-biosciences/ai-preferences/terremoto-biosciences-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/terremoto-biosciences-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/terremoto-biosciences/data-license/terremoto-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terremoto-biosciences-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: Terremoto Biosciences is a clinical-stage covalent small-molecule drug developer whose entire public surface is a WordPress marketing site (science, pipeline, news, careers) — every contract probe missed (no OpenAPI/Swagger at the root, no /graphql, no /mcp, no agent card, and none of api./developers./docs./portal.terremotobio.com resolve in DNS), leaving only the WordPress CMS's own incidental /wp-json/ route index and an All in One SEO-generated llms.txt, neither of which is a product API.
  evidence:
  - status: 404
    url: https://terremotobio.com/openapi.json
  - status: 404
    url: https://terremotobio.com/graphql
  - status: 404
    url: https://terremotobio.com/.well-known/agent-card.json
  - status: 0
    url: https://api.terremotobio.com/
  - status: 200
    url: https://terremotobio.com/llms.txt
  - status: 200
    url: https://terremotobio.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-30'
description: 'Terremoto Biosciences is a privately held, clinical-stage biotechnology company based in South San Francisco, California, building a covalent drug discovery and development engine around lysine-based covalency. Founded in 2022 by veterans of Principia Biopharma and backed by OrbiMed and Third Rock Ventures across Series A ($75M), Series B ($175M) and Series C ($108M) financings, the company designs highly selective small-molecule medicines aimed both at improving on known drug targets and at reaching targets previously considered undruggable. Its lead program, TER-2013, is an AKT1-selective inhibitor granted FDA Fast Track designation for breast cancer, with additional work in oncology and hereditary hemorrhagic telangiectasia. Terremoto is a therapeutics developer, not a software vendor: it publishes no public API, developer portal, SDK or machine-readable API contract, and its public web surface is a corporate marketing site covering science, pipeline, news and careers.'
image: https://terremotobio.com/wp-content/uploads/Terremoto_Footer_Logo.png
layout: provider
modified: '2026-08-30'
name: Terremoto Biosciences
nav: Providers
network: true
overview: 'Terremoto Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Life Sciences.


  Terremoto Biosciences'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.68
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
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
screenshot: https://apis.io/screenshots/terremoto-biosciences/terremoto-biosciences-2026-09-02T163206.png
security:
- kind: domain-security
  name: Terremoto Biosciences Domain Security
  slug: terremoto-biosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: terremoto-biosciences
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Life Sciences
- Oncology
- Healthcare
- Clinical Stage
- Small Molecule
website: https://terremotobio.com/
---
