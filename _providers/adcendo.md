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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/adcendo/security/adcendo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adcendo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adcendo.com/
- group: company
  title: ''
  type: About
  url: https://adcendo.com/adcendo/about/about-adcendo/
- group: other
  title: ''
  type: Pipeline
  url: https://adcendo.com/adcendo/our-science/pipeline/
- group: other
  title: ''
  type: Publications
  url: https://adcendo.com/adcendo/our-science/key-publications/
- group: operate
  title: ''
  type: PressReleases
  url: https://adcendo.com/adcendo/investors/press-releases/
- group: company
  title: ''
  type: BlogRSS
  url: https://adcendo.com/feed/
- group: company
  title: ''
  type: Careers
  url: https://adcendo.com/adcendo/your-careers-and-our-values/
- group: operate
  title: ''
  type: Contact
  url: https://adcendo.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adcendo.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://adcendo.com/cookie-policy/
- group: agent
  href: https://artifacts.apis.io/adcendo/llms/adcendo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adcendo-llms.txt
- group: other
  href: https://artifacts.apis.io/adcendo/privacy/adcendo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adcendo-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Adcendo is a clinical-stage biopharmaceutical company developing antibody-drug conjugates; its only machine-readable endpoint is the stock WordPress REST API of its marketing CMS at /wp-json/ (LiteSpeed, Wordfence, Divi and Google Site Kit plugin routes), and every OpenAPI, GraphQL, MCP and A2A discovery path on adcendo.com returns 404.
  evidence:
  - status: 404
    url: https://adcendo.com/openapi.json
  - status: 404
    url: https://adcendo.com/graphql
  - status: 404
    url: https://adcendo.com/.well-known/agent-card.json
  - status: 404
    url: https://adcendo.com/.well-known/security.txt
  - status: 200
    url: https://adcendo.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: Adcendo ApS is a clinical-stage biopharmaceutical company headquartered in Copenhagen, Denmark, with US operations in Boston, Massachusetts, developing a new generation of antibody-drug conjugates (ADCs) for cancers with high unmet medical need. Founded in 2017 out of research by Lars Henning Engelholm and Niels Behrendt, the company advances a clinical and pre-clinical pipeline that includes ADCE-T02 (targeting Tissue Factor, in the Phase 1b Tiffany-01 study across advanced solid tumors), ADCE-D01 (targeting uPARAP, granted FDA Fast Track designation for soft tissue sarcoma), and the pre-clinical ADCE-B05. Adcendo is a privately held, venture-backed therapeutics developer; it publishes a corporate website, pipeline and publications pages, and investor press releases, but it operates no developer program, public API, or machine-readable API contract.
image: https://adcendo.com/wp-content/uploads/adcendo-logo.png
layout: provider
modified: '2026-08-06'
name: Adcendo
nav: Providers
network: true
overview: Adcendo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Life Sciences.
random_paper: 38
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adcendo/adcendo-2026-08-07T160906.png
security:
- kind: domain-security
  name: Adcendo Domain Security
  slug: adcendo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adcendo
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Life Sciences
- Antibody-Drug Conjugates
- Clinical Stage
- Denmark
website: https://adcendo.com/
---
