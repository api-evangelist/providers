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
  href: https://artifacts.apis.io/blossomhill-therapeutics/security/blossomhill-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blossomhill-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bhtherapeutics.com/
- group: company
  title: ''
  type: About
  url: https://bhtherapeutics.com/about-us/
- group: other
  title: ''
  type: Pipeline
  url: https://bhtherapeutics.com/pipeline/
- group: company
  title: ''
  type: Investors
  url: https://bhtherapeutics.com/investors/
- group: company
  title: ''
  type: Blog
  url: https://bhtherapeutics.com/news/
- group: operate
  title: ''
  type: PressReleases
  url: https://bhtherapeutics.com/press-releases/
- group: company
  title: ''
  type: BlogRSS
  url: https://bhtherapeutics.com/feed/
- group: operate
  title: ''
  type: Contact
  url: https://bhtherapeutics.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://bhtherapeutics.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bhtherapeutics.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bhtherapeutics.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://bhtherapeutics.com/cookie-policy/
- group: agent
  href: https://artifacts.apis.io/blossomhill-therapeutics/llms/blossomhill-therapeutics-llms.txt
  title: llms.txt (published, but every link points at staging)
  type: LLMsTxt
  url: llms/blossomhill-therapeutics-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blossomhill-therapeutics-inc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/bhtherapeutics
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/blossomhill-therapeutics_stock/
- group: commercial
  href: https://artifacts.apis.io/blossomhill-therapeutics/terms/blossomhill-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blossomhill-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blossomhill-therapeutics/privacy/blossomhill-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blossomhill-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blossomhill-therapeutics/eligibility/blossomhill-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blossomhill-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/blossomhill-therapeutics/data-license/blossomhill-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blossomhill-therapeutics-data-license.yml
coverage:
  checked: '2026-08-07'
  detail: BlossomHill is a clinical-stage oncology drug-discovery company with no developer site and no API product; every OpenAPI, GraphQL, MCP and agent-card path on bhtherapeutics.com returns 404, api./docs./developer.bhtherapeutics.com do not resolve, and the only machine-readable surface on the domain is the default WordPress /wp-json REST root its marketing CMS exposes.
  evidence:
  - status: 404
    url: https://bhtherapeutics.com/openapi.json
  - status: 404
    url: https://bhtherapeutics.com/.well-known/agent-card.json
  - status: 404
    url: https://bhtherapeutics.com/graphql
  - status: 200
    url: https://bhtherapeutics.com/wp-json/
  - status: 401
    url: https://stg-blossomhill-build.kinsta.cloud/
  reason: not-a-software-company
  state: none
created: '2026-08-07'
description: 'BlossomHill Therapeutics is a privately held, clinical-stage biopharmaceutical company headquartered in San Diego, California, founded in 2020 by drug designer J. Jean Cui, Ph.D. and biotech operator Y. Peter Li, Ph.D., M.B.A. It develops intelligently designed small-molecule medicines for oncology and autoimmune disease, led by BH-30643, a first-in-class macrocyclic non-covalent mutant-selective OMNI-EGFR inhibitor for EGFR- and HER2-mutated non-small cell lung cancer, and BH-30236, a macrocyclic CLK inhibitor for relapsed or refractory acute myeloid leukemia and higher-risk myelodysplastic syndrome. The company is a drug discovery business, not a software vendor: it publishes no public API, SDK, developer portal or machine-readable specification.'
image: https://bhtherapeutics.com/wp-content/uploads/logo-stacked.svg
layout: provider
modified: '2026-08-07'
name: BlossomHill Therapeutics
nav: Providers
network: true
overview: 'BlossomHill Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Drug Discovery.


  BlossomHill Therapeutics'' developer surface includes engineering blog and 20 more developer resources.'
random_paper: 14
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
    base: 12.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 57.1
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
screenshot: https://apis.io/screenshots/blossomhill-therapeutics/blossomhill-therapeutics-2026-08-07T162640.png
security:
- kind: domain-security
  name: BlossomHill Therapeutics Domain Security
  slug: blossomhill-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blossomhill-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Drug Discovery
- Clinical Trials
- Life Sciences
- Precision Medicine
website: https://bhtherapeutics.com/
---
