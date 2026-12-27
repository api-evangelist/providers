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
  href: https://artifacts.apis.io/evozyne/security/evozyne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evozyne-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evozyne.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Evozyne
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evozyne.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evozyne.com/privacy-policy/
- group: company
  title: ''
  type: News
  url: https://evozyne.com/about-us/news/
- group: company
  title: ''
  type: Careers
  url: https://evozyne.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://evozyne.com/contact-us/
- group: other
  title: ''
  type: Products
  url: https://evozyne.com/platform/
- group: other
  title: ''
  type: Research
  url: https://evozyne.com/platform/science/
- group: company
  title: ''
  type: About
  url: https://evozyne.com/about-us/
- group: agent
  href: https://artifacts.apis.io/evozyne/llms/evozyne-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evozyne-llms.txt
- group: commercial
  href: https://artifacts.apis.io/evozyne/terms/evozyne-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evozyne-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evozyne/privacy/evozyne-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evozyne-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/evozyne/data-license/evozyne-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evozyne-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Evozyne is a clinical-stage protein therapeutics company whose product is a drug pipeline rather than software, and evozyne.com is a WordPress marketing site where /openapi.json, /graphql and every /.well-known/ path 404 while api., docs. and developer.evozyne.com do not resolve in DNS at all.
  evidence:
  - status: 404
    url: https://evozyne.com/openapi.json
  - status: 404
    url: https://evozyne.com/graphql
  - status: 404
    url: https://evozyne.com/.well-known/agent-card.json
  - status: 404
    url: https://evozyne.com/llms.txt
  - status: 200
    url: https://evozyne.com/
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: 'Evozyne is an AI-native protein therapeutics company founded in 2020 by Paragon Biosciences and headquartered in Chicago, Illinois. It combines generative machine learning with directed evolution and high-throughput biology to design de novo proteins — which it brands Natural Machines — and advance them as engineered protein therapeutics for immune-mediated diseases. The platform pairs AI protein design with wet-lab build-and-test cycles, and the company has collaborated with NVIDIA on model work and with the Gates Foundation on sustainability applications. Evozyne is a drug-discovery organization rather than a software vendor: it publishes a corporate website, a pipeline page, scientific publications and news, but no public API, developer portal, SDK or machine-readable specification of any kind.'
image: https://evozyne.com/wp-content/themes/evozyne/markup/dist/images/logo.svg
layout: provider
modified: '2026-08-12'
name: Evozyne
nav: Providers
network: true
overview: 'Evozyne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Artificial Intelligence, and Protein Design.


  Evozyne''s developer surface includes product news and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evozyne/evozyne-2026-09-02T145446.png
security:
- kind: domain-security
  name: Evozyne Domain Security
  slug: evozyne-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evozyne
tags:
- Company
- Biotechnology
- Life Sciences
- Artificial Intelligence
- Protein Design
- Drug Discovery
- Therapeutics
- Immunology
- Machine Learning
website: https://evozyne.com/
---
