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
- group: other
  href: https://artifacts.apis.io/fraunhofer-iais/hosts/fraunhofer-iais-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fraunhofer-iais-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fraunhofer-iais/security/fraunhofer-iais-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fraunhofer-iais-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iais.fraunhofer.de/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fraunhofer-iais
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iais.fraunhofer.de/de/datenschutzerklaerung.html
- group: operate
  title: ''
  type: Support
  url: https://www.iais.fraunhofer.de/de/kontakt.html
- group: company
  title: ''
  type: Blog
  url: https://www.iais.fraunhofer.de/de/presse/presseinformationen.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fraunhofer-iais
coverage:
  checked: '2026-11-24'
  detail: Fraunhofer IAIS is an applied AI research institute whose site offers studies, press and contact pages but no API docs, llms.txt or spec; its GitHub org (69 repos) holds research code only.
  evidence:
  - status: 200
    url: https://www.iais.fraunhofer.de/
  - status: 404
    url: https://www.iais.fraunhofer.de/llms.txt
  - status: 403
    url: https://www.iais.fraunhofer.de/openapi.json
  - status: 200
    url: https://github.com/fraunhofer-iais
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Fraunhofer IAIS (Fraunhofer Institute for Intelligent Analysis and Information Systems), based in Sankt Augustin, Germany, is an applied research institute of the Fraunhofer-Gesellschaft working on artificial intelligence, machine learning, big data and trustworthy AI for industry and the public sector. It publishes research code on GitHub but runs no public developer API program.
image: https://www.iais.fraunhofer.de/de/jcr:content/socialMediaImage.img.4col.large.jpg/1751882345745/IAISWebsite-Preview-Startseite-2.jpg
layout: provider
modified: '2026-11-24'
name: Fraunhofer IAIS
nav: Providers
network: true
overview: 'Fraunhofer IAIS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Artificial Intelligence, Machine Learning, and Germany.


  Fraunhofer IAIS''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fraunhofer-iais/fraunhofer-iais-2026-12-08T210722.png
security:
- kind: domain-security
  name: Fraunhofer IAIS Domain Security
  slug: fraunhofer-iais-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fraunhofer-iais
tags:
- Company
- Research
- Artificial Intelligence
- Machine Learning
- Germany
- Open Source
website: https://www.iais.fraunhofer.de/
---
