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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party R package for importing, transforming, and visualizing PicnicHealth real-world research data (cohorts, medications, labs, clinical codes). Distributed via PicnicHealth's Posit/RStudio Pack
  name: PicnicHealth Research Data (R Package)
  slug: picnichealth-research-data-r-package
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://picnic.ai/news
- group: auth
  href: https://artifacts.apis.io/picnicai/security/picnicai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picnicai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://picnic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rdocs.picnichealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://data-docs.picnichealth.com/reference/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://rdocs.picnichealth.com/articles/PicnicHealth.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/picnichealth
- group: start
  title: ''
  type: SignUp
  url: https://picnichealth.com/
- group: build
  href: https://artifacts.apis.io/picnicai/packages/picnicai-packages.yml
  title: ''
  type: Packages
  url: packages/picnicai-packages.yml
- group: build
  href: https://artifacts.apis.io/picnicai/packages/picnicai-packages.yml
  title: ''
  type: SDKs
  url: packages/picnicai-packages.yml
- group: agent
  href: https://artifacts.apis.io/picnicai/llms/picnicai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picnicai-llms.txt
- group: agent
  href: https://artifacts.apis.io/picnicai/well-known/picnicai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/picnicai-well-known.yml
created: '2026-07-17'
description: PicnicHealth (PicnicAI; legally Mission Health Labs, Inc.) is a San Francisco health-data company and Y Combinator alum (S14, founded 2014) that turns patients' fragmented medical records into structured, research-ready real-world datasets. Its consumer product gives patients a unified timeline of care across every provider, while PicnicResearch supplies de-identified, ontology-mapped (RxNorm, SNOMED, LOINC, ICD) real-world data to biopharma via AI extraction plus human clinical curation. The primary developer surface is a first-party R package distributed through PicnicHealth's own Posit/RStudio Package Manager for importing and visualizing research cohorts.
image: https://picnic.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.picnichealth.com over HTTP.
  name: Picnicai MCP Server
  slug: picnicai
modified: '2026-10-06'
name: Picnicai
nav: Providers
network: true
overview: 'Picnicai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare Data, Clinical Research, and Real-World Data.


  Picnicai''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, and 7 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 16.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 14.7
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/picnicai/picnicai-2026-09-02T151226.png
security:
- kind: domain-security
  name: Picnicai Domain Security
  slug: picnicai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: picnicai
tags:
- Company
- Health
- Healthcare Data
- Clinical Research
- Real-World Data
- Machine Learning
- Medical Records
- Life Sciences
website: https://picnic.ai/
---
