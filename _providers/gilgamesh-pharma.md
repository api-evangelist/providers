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
  href: https://artifacts.apis.io/gilgamesh-pharma/security/gilgamesh-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gilgamesh-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gilgameshpharmaceutical.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gilgamesh-pharmaceuticals/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/gilgameshrx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcusercontent.com/6c3f21fb747d330b7d588cc87/files/e79eefcc-bae9-6748-dc85-17d889fdb1af/Gilgamesh_Privacy_and_Expanded_Access_Policy_08.14.26.pdf
- group: other
  title: ''
  type: Listing
  url: https://forgeglobal.com/gilgamesh-pharma_stock/
- group: other
  href: https://artifacts.apis.io/gilgamesh-pharma/privacy/gilgamesh-pharma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gilgamesh-pharma-privacy-policy.yml
coverage:
  checked: '2026-08-21'
  detail: Gilgamesh Pharma is a clinical-stage drug developer whose entire web presence is a single static marketing page on tiiny.host; /developers, /api, /docs, /openapi.json, /graphql, /llms.txt and every /.well-known/ path all return the site's own 404, and the company ships molecules (bretisilocin, blixeprodil) rather than software, so there is no API to publish.
  evidence:
  - status: 200
    url: https://www.gilgameshpharmaceutical.com/
  - status: 404
    url: https://www.gilgameshpharmaceutical.com/developers
  - status: 404
    url: https://www.gilgameshpharmaceutical.com/openapi.json
  - status: 404
    url: https://www.gilgameshpharmaceutical.com/.well-known/agent-card.json
  reason: not-a-software-company
  state: none
created: '2026-08-21'
description: 'Gilgamesh Pharma (Gilgamesh Pharmaceuticals, Inc.) is a New York based clinical-stage neuroscience company founded in 2019 that develops rapid-acting, next-generation therapeutics for psychiatric and substance use disorders. Its discovery and translational platform combines medicinal chemistry, neurocircuitry science, electrophysiology and machine learning to identify new chemical entities, and its pipeline spans short-acting 5-HT2A receptor agonists, NMDA receptor antagonists, non-hallucinogenic neuroplastogens, cardiac-safe ibogaine analogs and M1/M4 muscarinic programs. Lead assets include bretisilocin (GM-2505), acquired by AbbVie in August 2025, and blixeprodil (GM-1020), an orally bioavailable NMDAR antagonist in Phase 2 for major depressive disorder. Gilgamesh is a drug developer, not a software vendor: it publishes no developer program, public API, SDK or machine-readable specification of any kind.'
layout: provider
modified: '2026-08-21'
name: Gilgamesh Pharma
nav: Providers
network: true
overview: Gilgamesh Pharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Life Sciences, and Neuroscience.
random_paper: 23
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gilgamesh-pharma/gilgamesh-pharma-2026-09-02T145605.png
security:
- kind: domain-security
  name: Gilgamesh Pharma Domain Security
  slug: gilgamesh-pharma-domain-security
  summary_line: TLSv1.3
slug: gilgamesh-pharma
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Life Sciences
- Neuroscience
- Mental Health
- Clinical Trials
- Drug Discovery
- Health
website: https://www.gilgameshpharmaceutical.com/
---
