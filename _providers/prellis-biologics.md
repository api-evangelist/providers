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
  href: https://artifacts.apis.io/prellis-biologics/security/prellis-biologics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prellis-biologics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prellisbio.com/
- group: company
  title: ''
  type: About
  url: https://prellisbio.com/about
- group: company
  title: ''
  type: Blog
  url: https://prellisbio.com/news-and-media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prellisbio.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://prellisbio.com/contacts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PrellisBiologics
- group: agent
  href: https://artifacts.apis.io/prellis-biologics/llms/prellis-biologics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prellis-biologics-llms.txt
- group: other
  href: https://artifacts.apis.io/prellis-biologics/privacy/prellis-biologics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prellis-biologics-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Prellis Biologics sells antibody discovery collaborations and licensed therapeutic programs to pharma partners rather than software — its entire site is fourteen marketing pages with no developer, docs, platform or login section, and api./docs./developer./app.prellisbio.com do not resolve at all.
  evidence:
  - status: 200
    url: https://prellisbio.com/sitemap.xml
  - status: 404
    url: https://prellisbio.com/openapi.json
  - status: 404
    url: https://prellisbio.com/.well-known/agent-card.json
  - status: 404
    url: https://prellisbio.com/llms.txt
  - status: 404
    url: https://prellisbio.com/graphql
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Prellis Biologics is a Berkeley, California biotechnology company that discovers fully human antibody therapeutics by combining wet-lab human immunology with machine learning. Its EXIS (Externalized Immune System) platform uses LNO lymph node organoids — 3D tissue printed with holographic two-photon photolithography — to recreate human lymph node biology in vitro, raise true human antibody responses across genetically diverse donors, and feed the resulting sequence and characterization data into generative AI models that predict and optimize candidates in an iterative lab loop. The company sells antibody discovery collaborations and licensed therapeutic programs to pharmaceutical partners rather than software, and publishes no public developer program, API, SDK, or machine-readable specification.
image: https://cdn.sanity.io/images/km3brrze/production/7c3deebab6b574ce1b0943968cacc7c22cf94f20-1200x630.jpg
layout: provider
modified: '2026-08-05'
name: Prellis Biologics
nav: Providers
network: true
overview: 'Prellis Biologics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Antibody Discovery, and Drug Discovery.


  Prellis Biologics'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prellis-biologics/prellis-biologics-2026-09-02T151927.png
security:
- kind: domain-security
  name: Prellis Biologics Domain Security
  slug: prellis-biologics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: prellis-biologics
tags:
- Company
- Biotechnology
- Life Sciences
- Antibody Discovery
- Drug Discovery
- Artificial Intelligence
- Machine Learning
- Bioprinting
- Therapeutics
- Research
website: https://prellisbio.com/
---
