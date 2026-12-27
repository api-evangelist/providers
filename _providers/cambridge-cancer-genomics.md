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
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cambridge-cancer-genomics/security/cambridge-cancer-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cambridge-cancer-genomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://us.dantelabs.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ccgenomics
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://us.dantelabs.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Cambridge Cancer Genomics (CCG.ai) was a Cambridge, UK precision-oncology company founded in 2015 out of the University of Cambridge, building OncOS, an AI/machine-learning platform that analyzed genomic data from liquid biopsies (circulating tumor DNA) to help oncologists track tumor evolution and personalize cancer treatment. The company was a Y Combinator alumnus in the digital-biology sector and was acquired by Dante Labs in June 2021, after which OncOS was folded into Dante Labs' genomics platform. As of this enrichment pass the CCG.ai domain redirects to a domain-sale marketplace and the company operates no independent public developer or API surface; its historical first-party code lives only in the ccgenomics GitHub organization (research repositories, not published API SDKs).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cambridge-cancer-genomics.png
layout: provider
modified: '2026-07-18'
name: Cambridge Cancer Genomics
nav: Providers
network: true
overview: Cambridge Cancer Genomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Biology, Precision Oncology, Genomics, and Machine Learning.
random_paper: 9
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 12.1
      score: 4.2
      weight: 0.15
    base: 7.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cambridge-cancer-genomics/cambridge-cancer-genomics-2026-07-25T204259.png
security:
- kind: domain-security
  name: Cambridge Cancer Genomics Domain Security
  slug: cambridge-cancer-genomics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cambridge-cancer-genomics
tags:
- Company
- Digital Biology
- Precision Oncology
- Genomics
- Machine Learning
- Healthcare
- Cancer Research
- Bioinformatics
website: https://us.dantelabs.com
---
