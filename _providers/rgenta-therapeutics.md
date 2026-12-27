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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rgenta-therapeutics/security/rgenta-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rgenta-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rgentatx.com/
- group: company
  title: ''
  type: About
  url: https://www.rgentatx.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.rgentatx.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rgentatx.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.rgentatx.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.rgentatx.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rgenta-therapeutics-inc/
- group: agent
  href: https://artifacts.apis.io/rgenta-therapeutics/llms/rgenta-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rgenta-therapeutics-llms.txt
- group: other
  href: https://artifacts.apis.io/rgenta-therapeutics/privacy/rgenta-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rgenta-therapeutics-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Rgenta Therapeutics is a clinical-stage drug developer whose product is a molecule, not software; its single public host is a Wix marketing site whose own llms.txt enumerates all eleven pages it serves and none of them is a developer, API or data page.
  evidence:
  - status: 200
    url: https://www.rgentatx.com/llms.txt
  - status: 404
    url: https://www.rgentatx.com/openapi.json
  - status: 404
    url: https://www.rgentatx.com/.well-known/agent-card.json
  - status: 404
    url: https://www.rgentatx.com/graphql
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Rgenta Therapeutics is a clinical-stage biotechnology company headquartered at 300 TradeCenter, Woburn, Massachusetts, developing a pipeline of oral, small-molecule RNA-targeting medicines with an initial focus on oncology and neurological disorders. Its discovery platform mines large-scale genomics data to identify targetable RNA processing events, then designs small molecules that modulate the interactions among the spliceosome, RNA-binding regulatory proteins and RNA itself in order to shut down production of disease-driving proteins previously considered undruggable. Its lead clinical asset, RGT-61159, is an orally available modulator of MYB splicing in development for adenoid cystic carcinoma and colorectal cancer, and its RSwitch technology applies the same chemistry to tune transgene expression in AAV-delivered gene and cell therapies. Rgenta is a therapeutics developer, not a software vendor: it publishes no API, no developer portal and no machine-readable API contract
  of any kind.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-26'
name: Rgenta Therapeutics
nav: Providers
network: true
overview: 'Rgenta Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Drug Discovery.


  Rgenta Therapeutics'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rgenta-therapeutics/rgenta-therapeutics-2026-09-02T153749.png
security:
- kind: domain-security
  name: Rgenta Therapeutics Domain Security
  slug: rgenta-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rgenta-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Drug Discovery
- Oncology
- RNA Therapeutics
- Healthcare
website: https://www.rgentatx.com/
---
