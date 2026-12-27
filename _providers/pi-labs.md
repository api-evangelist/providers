---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OpenAPI-compatible REST API for scoring, calibrating, and optimizing LLM outputs against rubrics of natural-language questions. Authenticated with an API key (WITHPI_API_KEY) sent as an Authorization '
  name: Pi Scoring API
  slug: pi-scoring-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/pi-labs/security/pi-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pi-labs-domain-security.yml
- group: other
  title: Microsoft
  type: ParentCompany
  url: https://apis.io/providers/microsoft/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://withpi.ai
- group: docs
  title: ''
  type: Documentation
  url: https://code.withpi.ai
- group: docs
  title: ''
  type: APIReference
  url: https://code.withpi.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://code.withpi.ai/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withpi
- group: operate
  title: ''
  type: ChangeLog
  url: https://withpi.ai/release-notes
- group: build
  href: https://artifacts.apis.io/pi-labs/packages/pi-labs-packages.yml
  title: ''
  type: Packages
  url: packages/pi-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/pi-labs/packages/pi-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/pi-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/pi-labs/authentication/pi-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pi-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/pi-labs/conventions/pi-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pi-labs-conventions.yml
- group: agent
  href: https://artifacts.apis.io/pi-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pi-labs/llms/pi-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pi-labs-llms.txt
created: '2026-07-17'
description: Pi Labs (withpi.ai) is an applied-AI company, backed by Accel and later acquired by Microsoft, that builds tooling to evaluate and enhance AI applications. Its core product, Pi Scorer, is a deterministic, roughly 200ms foundation model that scores any text against a rubric of natural-language questions — reported to be about 500x more efficient than using an LLM as a judge. Teams use it to calibrate rubrics, gate and rank LLM outputs, and close the loop across training, inference, and feedback. The scoring engine is exposed as an OpenAPI-compatible REST API at api.withpi.ai with official Python and TypeScript SDKs (both published as "withpi"), a copilot for building scoring specs, and a Promptfoo integration (Pi Scorer).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pi-labs.png
layout: provider
modified: '2026-07-20'
name: Pi Labs
nav: Providers
network: true
overview: 'Pi Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Evaluation, LLM, and Scoring.


  Pi Labs'' developer surface includes documentation, API reference, getting-started guide, changelog, authentication, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 16.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 15.8
  provenance:
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pi Labs Authentication
  slug: pi-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pi Labs Domain Security
  slug: pi-labs-domain-security
  summary_line: DMARC
skill_count: 1
skills:
- name: Score an LLM output with Pi Labs
  slug: pi-labs-score-llm-output
  url: https://artifacts.apis.io/pi-labs/skills/pi-labs-score-llm-output.md
slug: pi-labs
tags:
- Company
- Artificial Intelligence
- Evaluation
- LLM
- Scoring
- Machine Learning
- Developer Tools
website: https://withpi.ai
---
