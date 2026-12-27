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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.insitro.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.insitro.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/insitro
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.insitro.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.insitro.com/join-us/
- group: build
  href: https://artifacts.apis.io/insitro/packages/insitro-packages.yml
  title: ''
  type: Packages
  url: packages/insitro-packages.yml
- group: agent
  href: https://artifacts.apis.io/insitro/well-known/insitro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insitro-well-known.yml
- group: auth
  href: https://artifacts.apis.io/insitro/well-known/insitro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/insitro-security.txt
- group: auth
  href: https://artifacts.apis.io/insitro/security/insitro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insitro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/insitro/security/insitro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/insitro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/insitro/well-known/insitro-security.txt
  title: ''
  type: Security
  url: well-known/insitro-security.txt
- group: other
  href: https://artifacts.apis.io/insitro/privacy/insitro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insitro-privacy-policy.yml
created: '2026-07-17'
description: insitro is a machine-learning-driven drug discovery and development company founded in 2018 by Daphne Koller and headquartered in South San Francisco, California. It combines large-scale in vitro cellular data generated in its own automated labs with human clinical and genetic data to build predictive models of biology, aiming to bring better drugs faster to the patients most likely to benefit. Its therapeutic focus spans metabolism, oncology, and neuroscience, and its interdisciplinary teams pair life scientists, data scientists, and engineers. insitro operates no public developer API; it maintains open-source research and infrastructure tooling (such as the redun workflow engine) on its GitHub organization. Backed by a16z, GV, and the SoftBank Vision Fund.
image: https://www.insitro.com/wp-content/uploads/2023/11/logo-insitro.png
layout: provider
modified: '2026-10-06'
name: insitro
nav: Providers
network: true
overview: insitro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drug Discovery, Machine Learning, Biotechnology, and Life Sciences.
random_paper: 16
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 9.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insitro/insitro-2026-10-11T190600.png
security:
- kind: domain-security
  name: insitro Domain Security
  slug: insitro-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: insitro Vulnerability Disclosure
  slug: insitro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: insitro
tags:
- Company
- Drug Discovery
- Machine Learning
- Biotechnology
- Life Sciences
- Genomics
- Pharmaceuticals
- Artificial Intelligence
website: https://www.insitro.com
---
