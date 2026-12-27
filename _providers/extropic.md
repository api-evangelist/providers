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
    consent_identity: false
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/extropic-ai/thrml/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/extropic-ai/thrml/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/extropic-ai/thrml/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/extropic-ai/thrml/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://extropic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thrml.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.thrml.ai/api-pgm.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.thrml.ai/getting-started.html
- group: company
  title: ''
  type: Blog
  url: https://extropic.ai/writing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/extropic-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/extropic-ai/thrml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://extropic.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://extropic.ai/terms-of-service
- group: build
  href: https://artifacts.apis.io/extropic/packages/extropic-packages.yml
  title: ''
  type: Packages
  url: packages/extropic-packages.yml
- group: build
  href: https://artifacts.apis.io/extropic/packages/extropic-packages.yml
  title: ''
  type: SDKs
  url: packages/extropic-packages.yml
- group: agent
  href: https://artifacts.apis.io/extropic/llms/extropic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extropic-llms.txt
- group: agent
  href: https://artifacts.apis.io/extropic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/extropic/security/extropic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extropic-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/extropic/terms/extropic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/extropic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/extropic/privacy/extropic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/extropic-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/extropic/data-license/extropic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/extropic-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/extropic-ai/thrml-skill
created: '2026-07-17'
description: 'Extropic is a hardware company building thermodynamic (probabilistic) computing systems designed to run generative AI workloads at dramatically lower energy cost than GPUs. Its core hardware is the Thermodynamic Sampling Unit (TSU) — an inherently probabilistic chip whose physics natively performs the sampling that probabilistic AI algorithms depend on — together with the XTR-0 prototype platform for low-latency communication between Extropic chips and traditional processors. Extropic also develops THRML, an open-source JAX library for building and sampling probabilistic graphical models (block Gibbs sampling and energy-based models), which serves as a simulator and prototyping surface for the block-sampling programs that will one day run on TSU hardware. Extropic is not an API provider: it ships no REST/GraphQL API, developer portal, or hosted service — its public developer surface is the THRML Python library, its documentation, and an agent skill. Backed by Kindred Ventures;
  surfaced to the API Evangelist network as an AI-hardware portfolio company.'
image: https://extropic.ai/
layout: provider
modified: '2026-07-19'
name: Extropic
nav: Providers
network: true
overview: 'Extropic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Hardware, Semiconductors, and Thermodynamic Computing.


  Extropic''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 18 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 13.2
      score: 8.5
      weight: 0.15
    - against: base
      contribution: 3.13
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.1
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 21.1
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/extropic/extropic-2026-08-07T165150.png
security:
- kind: domain-security
  name: Extropic Domain Security
  slug: extropic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: thrml
  slug: extropic-thrml
  url: https://artifacts.apis.io/extropic/skills/extropic-thrml.md
slug: extropic
tags:
- Company
- Artificial Intelligence
- Hardware
- Semiconductors
- Thermodynamic Computing
- Probabilistic Computing
- Energy-Based Models
- Machine Learning
- Open Source
website: https://extropic.ai/
---
