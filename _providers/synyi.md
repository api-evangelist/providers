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
  href: https://artifacts.apis.io/synyi/security/synyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synyi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.synyi.com/media/news
- group: operate
  title: ''
  type: Support
  url: https://www.synyi.com/about/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synyi
- group: build
  href: https://artifacts.apis.io/synyi/packages/synyi-packages.yml
  title: ''
  type: Packages
  url: packages/synyi-packages.yml
- group: agent
  href: https://artifacts.apis.io/synyi/llms/synyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synyi-llms.txt
- group: design
  href: https://artifacts.apis.io/synyi/conformance/synyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synyi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/synyi/conformance/synyi-conformance.yml
  title: ''
  type: Compliance
  url: conformance/synyi-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/synyi/plans/synyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synyi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/synyi/rate-limits/synyi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synyi-rate-limits.yml
coverage:
  checked: '2026-08-29'
  detail: Synyi ships hospital-deployed enterprise AI systems in China and publishes no developer program at all — www.synyi.com answers /api, /docs, /developer, /openapi.json and even its own /en English site with a blanket 302 to the homepage, api.synyi.com is a wildcard vhost returning 503 with no upstream, and open.synyi.com serves the stock nginx default page, so there is no API to gate and no contract that was withheld.
  evidence:
  - status: 302
    url: https://www.synyi.com/openapi.json
  - status: 302
    url: https://www.synyi.com/developer
  - status: 503
    url: https://api.synyi.com/openapi.json
  - status: 404
    url: https://open.synyi.com/openapi.json
  - status: 302
    url: https://www.synyi.com/.well-known/agent-card.json
  - status: 302
    url: https://www.synyi.com/en
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: Synyi (森亿智能 / Shanghai Synyi Medical Technology Co., Ltd.) is a Shanghai-based medical artificial-intelligence company founded in April 2016 that builds AI and big-data systems for hospitals. Its platform uses medical natural-language processing, large-scale medical knowledge graphs and multi-agent LLM applications to normalize and mine the unstructured clinical records held in Chinese hospital information systems, and sells that capability as deployed hospital software spanning clinical decision support, medical-record quality control, hospital operations management, an AI-driven clinic model and clinical research tooling. IDC's "China Healthcare Big Data Solution Market Share, 2023" ranked Synyi first in its market. Synyi publishes no public API, no developer portal and no machine-readable contract; its products are enterprise systems deployed inside customer hospitals and reached through a direct sales motion.
image: https://www.synyi.com/static/images/home/colorLogo.png
layout: provider
modified: '2026-08-29'
name: Synyi
nav: Providers
network: true
overview: 'Synyi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Machine Learning, and Natural Language Processing.


  Synyi''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Synyi Plans Pricing
  plan_count: 0
  slug: synyi-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Synyi Rate Limits
  slug: synyi-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 12.1
      score: 8.1
      weight: 0.15
    base: 11.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 10.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synyi/synyi-2026-09-02T161645.png
security:
- kind: domain-security
  name: Synyi Domain Security
  slug: synyi-domain-security
  summary_line: no transport/DNS hardening detected
slug: synyi
tags:
- Company
- Healthcare
- Artificial Intelligence
- Machine Learning
- Natural Language Processing
- Medical Data
- Clinical Decision Support
- Hospital Information Systems
- Big Data
- China
website: https://www.synyi.com/
---
