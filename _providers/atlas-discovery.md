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
  href: https://artifacts.apis.io/atlas-discovery/security/atlas-discovery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas-discovery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlasdiscovery.bio
- group: company
  title: ''
  type: Blog
  url: https://atlasdiscovery.bio/blog.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atlas-discovery
- group: company
  title: ''
  type: Twitter
  url: https://x.com/atlasdiscovery0
created: '2026-07-17'
description: Atlas Discovery is an AI-powered biotechnology company (Y Combinator Summer 2026) building foundation models of human patient biology to predict how people will respond to drugs in clinical trials. Nine of ten drugs fail in trials because no animal model or cell in a dish reliably predicts a human response; Atlas Discovery trains models on preclinical and clinical data to improve trial design and rescue stalled drug programs. Its research spans single-cell representation learning (ExpressionVAE) and clinical response prediction, with work presented at ICLR '26, ICML '26, and CSHL '26. The company is an early-stage research lab with no public API, developer program, or product surface yet; this profile is maintained in the API Evangelist network as a portfolio lead awaiting a public developer offering.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atlas-discovery.png
layout: provider
modified: '2026-07-18'
name: Atlas Discovery
nav: Providers
network: true
overview: 'Atlas Discovery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Artificial Intelligence, and Machine Learning.


  Atlas Discovery''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.72
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlas-discovery/atlas-discovery-2026-07-25T201540.png
security:
- kind: domain-security
  name: Atlas Discovery Domain Security
  slug: atlas-discovery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlas-discovery
tags:
- Company
- Biotechnology
- Drug Discovery
- Artificial Intelligence
- Machine Learning
- Clinical Trials
- Foundation Models
- Life Sciences
website: https://atlasdiscovery.bio
---
