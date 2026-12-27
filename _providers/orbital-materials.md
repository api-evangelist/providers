---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/orbital-materials/security/orbital-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbital-materials-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orbitalindustries.com/
- group: company
  title: ''
  type: About
  url: https://www.orbitalindustries.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.orbitalindustries.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.orbitalindustries.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orbital-materials
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orbitalindustries.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbitalindustries.com/legal/privacy-policy
- group: build
  href: https://artifacts.apis.io/orbital-materials/packages/orbital-materials-packages.yml
  title: ''
  type: Packages
  url: packages/orbital-materials-packages.yml
- group: operate
  href: https://artifacts.apis.io/orbital-materials/changelog/orbital-materials-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orbital-materials-changelog.yml
- group: agent
  href: https://artifacts.apis.io/orbital-materials/llms/orbital-materials-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbital-materials-llms.txt
- group: commercial
  href: https://artifacts.apis.io/orbital-materials/plans/orbital-materials-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbital-materials-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orbital-materials/rate-limits/orbital-materials-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orbital-materials-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orbital-materials/terms/orbital-materials-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orbital-materials-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orbital-materials/privacy/orbital-materials-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orbital-materials-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orbital-materials/eligibility/orbital-materials-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orbital-materials-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/orbital-materials/data-license/orbital-materials-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orbital-materials-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Orbital Materials (now Orbital Industries) ships its only public programmable surface as a locally-run Apache-2.0 Python package, `orb-models` on PyPI, and its full sitemap lists no /developers, /docs, /api or /pricing page — the CurieOS platform is offered only through a "Wondering what CurieOS could do for your R&D?" contact form, and the platform hosts that do exist in DNS never answer a TLS handshake from the public internet.
  evidence:
  - status: 200
    url: https://www.orbitalindustries.com/sitemap.xml
  - status: 200
    url: https://www.orbitalindustries.com/openapi.json
  - status: 200
    url: https://www.orbitalindustries.com/llms.txt
  - status: 404
    url: https://www.orbitalindustries.com/docs
  - status: 404
    url: https://www.orbitalindustries.com/.well-known/agent-card.json
  - status: 404
    url: https://orbitalindustries.com/.well-known/agent.json
  - status: 0
    url: https://platform.orbitalindustries.com/
  - status: 200
    url: https://pypi.org/pypi/orb-models/json
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Orbital Materials (rebranded Orbital Industries in 2026) is an AI industrial company founded in 2022 by Jonathan Godwin, a former DeepMind researcher, with offices in London and San Francisco. It applies frontier AI to the discovery, testing and deployment of advanced materials and to the hardware and manufacturing built around them, co-designing materials and hardware together rather than sequentially. Its public technical output is a family of open-source machine-learned interatomic potentials — the Orb, Orb-v2/v3 and OrbMol foundation models for atomic simulation — distributed as the Apache-2.0 licensed `orb-models` Python package on PyPI and GitHub and as model weights on Hugging Face. Its internal platform, CurieOS, and its Orbital IT data-center module business are marketed through a contact form rather than a developer program. The company publishes no public HTTP API, developer portal, or machine-readable API contract of any kind.
image: https://www.orbitalindustries.com/og-image-main.jpg
layout: provider
modified: '2026-08-26'
name: Orbital Materials
nav: Providers
network: true
overview: 'Orbital Materials is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Materials Science, and Computational Chemistry.


  Orbital Materials'' developer surface includes engineering blog, support, changelog, and 14 more developer resources.'
plans:
- name: Orbital Materials Plans Pricing
  plan_count: 0
  slug: orbital-materials-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Orbital Materials Rate Limits
  slug: orbital-materials-rate-limits
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orbital-materials/orbital-materials-2026-09-02T150856.png
security:
- kind: domain-security
  name: Orbital Materials Domain Security
  slug: orbital-materials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orbital-materials
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Materials Science
- Computational Chemistry
- Scientific Computing
- Climate Technology
- Open Source Models
- Data Center
- Manufacturing
website: https://www.orbitalindustries.com/
---
