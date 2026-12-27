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
  href: https://artifacts.apis.io/elixiron-immunotherapeutics/security/elixiron-immunotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elixiron-immunotherapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/elixiron-immunotherapeutics/llms/elixiron-immunotherapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elixiron-immunotherapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://elixiron.com/
- group: company
  title: ''
  type: About
  url: https://elixiron.com/about.php
- group: operate
  title: ''
  type: Contact
  url: https://elixiron.com/contact.php
- group: company
  title: ''
  type: News
  url: https://elixiron.com/news.php
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elixiron-immunotherapeutics
coverage:
  checked: '2026-08-12'
  detail: Elixiron Immunotherapeutics is a clinical-stage biopharmaceutical company whose only production host, elixiron.com, serves a PHP corporate and investor-relations site whose 57-URL sitemap contains no developer, API or documentation page at all.
  evidence:
  - status: 200
    url: https://elixiron.com/sitemap.xml
  - status: 404
    url: https://elixiron.com/openapi.json
  - status: 404
    url: https://elixiron.com/.well-known/agent-card.json
  - status: 404
    url: https://elixiron.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: 'Elixiron Immunotherapeutics (Cayman) Limited is a clinical-stage biopharmaceutical company founded in 2017, with offices in Taipei, Taiwan and Cambridge, Massachusetts, developing precision immunotherapies for neuroinflammation, autoimmune disease and cancer. Its clinical pipeline is led by enrupatinib (EI-1071), a small-molecule CSF-1R inhibitor in development for Alzheimer''s disease and other neurodegenerative indications, and EI-001, a fully human anti-interferon-gamma monoclonal antibody in Phase 2 for vitiligo, alongside preclinical EI-012 (anti-CD36) and EI-220 (mRNA) oncology programs. The company publishes a corporate and investor-relations website only: there is no developer portal, public API, SDK, webhook surface or machine-readable specification of any kind on its own hosts.'
image: https://elixiron.com/dist/images/common/og.jpg
layout: provider
modified: '2026-08-12'
name: Elixiron Immunotherapeutics
nav: Providers
network: true
overview: 'Elixiron Immunotherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Immunotherapy, and Life Sciences.


  Elixiron Immunotherapeutics'' developer surface includes product news and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.52
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elixiron-immunotherapeutics/elixiron-immunotherapeutics-2026-09-02T145344.png
security:
- kind: domain-security
  name: Elixiron Immunotherapeutics Domain Security
  slug: elixiron-immunotherapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: elixiron-immunotherapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Immunotherapy
- Life Sciences
- Clinical Trials
- Healthcare
- Taiwan
website: https://elixiron.com/
---
