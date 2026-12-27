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
- group: company
  title: ''
  type: Blog
  url: https://www.dermbiont.com/blog/
- group: auth
  href: https://artifacts.apis.io/dermbiont/security/dermbiont-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dermbiont-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dermbiont.com/
- group: company
  title: ''
  type: About
  url: https://www.dermbiont.com/overview
- group: other
  title: ''
  type: Product
  url: https://www.dermbiont.com/platform
- group: other
  title: ''
  type: Platform
  url: https://www.dermbiont.com/dermatology-platform
- group: other
  title: ''
  type: Pipeline
  url: https://www.dermbiont.com/pipeline
- group: other
  title: ''
  type: Leadership
  url: https://www.dermbiont.com/leadership
- group: operate
  title: ''
  type: Contact
  url: https://www.dermbiont.com/contact-us
- group: operate
  title: ''
  type: Support
  url: https://www.dermbiont.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dermbiont
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/dermbiont
- group: agent
  href: https://artifacts.apis.io/dermbiont/llms/dermbiont-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dermbiont-llms.txt
coverage:
  checked: '2026-08-12'
  detail: DermBiont is a clinical-stage dermatology drug developer whose only product is the SM-030 topical candidate; its sole web property is a 30-page Squarespace corporate site with no developer, docs or API section anywhere in its sitemap, every OpenAPI, GraphQL, llms.txt and .well-known path returns 404, api.dermbiont.com does not resolve, and no GitHub organization or first-party package exists on any public registry.
  evidence:
  - status: 404
    url: https://www.dermbiont.com/openapi.json
  - status: 404
    url: https://www.dermbiont.com/graphql
  - status: 404
    url: https://www.dermbiont.com/llms.txt
  - status: 404
    url: https://www.dermbiont.com/.well-known/agent-card.json
  - status: 404
    url: https://www.dermbiont.com/.well-known/agent.json
  - status: 404
    url: https://www.dermbiont.com/.well-known/security.txt
  - status: 404
    url: https://api.github.com/orgs/dermbiont
  - status: 200
    url: https://www.dermbiont.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: 'DermBiont, Inc. is a Boston, Massachusetts clinical-stage dermatology therapeutics company founded in 2017 that develops targeted topical treatments addressing the root cause of skin disease rather than its symptoms. Its lead program SM-030 is a first-in-class topical PKC-beta inhibitor in development for melasma and other hyperpigmentation disorders of the skin, targeting excess melanin production; earlier programs included SM-020 for seborrheic keratosis and the live-bacterial DBI-001 and DBI-002 candidates for atopic dermatitis, tinea pedis and onychomycosis. The company describes an in-house discovery platform for microbiome-based therapeutics built on terabytes of DNA sequencing data from human skin samples across healthy individuals and patients, paired with a proprietary computational biology platform that identifies functions gained and lost by the skin microbiome. That computational platform is internal research tooling, not a product: DermBiont sells drug candidates
  and partnering opportunities, publishes no developer program, no public API, no SDK and no machine-readable API contract of any kind, and its website is a Squarespace-hosted corporate site.'
image: https://static1.squarespace.com/static/5be33300f93fd46b40da5761/t/629e316bea93f12ec9cc272d/1654534507403/DM-main-logo.png?format=1500w
layout: provider
modified: '2026-10-06'
name: DermBiont
nav: Providers
network: true
overview: 'DermBiont is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Dermatology, and Therapeutics.


  DermBiont''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 7.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dermbiont/dermbiont-2026-09-02T145239.png
security:
- kind: domain-security
  name: DermBiont Domain Security
  slug: dermbiont-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dermbiont
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Dermatology
- Therapeutics
- Skin Microbiome
- Microbiome
- Drug Discovery
- Clinical Stage
- Life Sciences
- Health
website: https://www.dermbiont.com/
---
