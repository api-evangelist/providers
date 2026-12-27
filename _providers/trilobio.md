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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Python interfaces for the core T-code components that drive a Trilobot fleet — Commands, Labware, Locations, Scripts — plus the T-code Servicer client for runtime control and the Integrator client for
  name: TCode API (tcode-api)
  slug: tcode-api-tcode-api
artifact_total: 4
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/trilobio/tcode-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/trilobio/tcode-api/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/trilobio/tcode-api/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.trilo.bio/
- group: start
  title: ''
  type: DeveloperPortal
  url: http://tcode.trilo.bio/
- group: docs
  title: ''
  type: Documentation
  url: http://tcode.trilo.bio/
- group: start
  title: ''
  type: GettingStarted
  url: http://tcode.trilo.bio/getting_started/index.html
- group: docs
  title: ''
  type: APIReference
  url: http://tcode.trilo.bio/api/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trilobio
- group: company
  title: ''
  type: Blog
  url: https://www.trilo.bio/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.trilo.bio/book-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trilo.bio/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trilo.bio/terms
- group: agent
  href: https://artifacts.apis.io/trilobio/llms/trilobio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trilobio-llms.txt
- group: auth
  href: https://artifacts.apis.io/trilobio/security/trilobio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trilobio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/trilobio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/trilobio/terms/trilobio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trilobio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trilobio/privacy/trilobio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trilobio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trilobio/eligibility/trilobio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trilobio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/trilobio/data-license/trilobio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trilobio-data-license.yml
created: '2026-07-17'
description: Trilobio builds whole-lab automation for genetic engineering, synthetic biology, and life-science research — affordable robotics "built by biologists, for biologists." The platform pairs the Trilobot (a self-calibrating, tool-changing lab robot with 16 deck slots), interchangeable gripper/pipette tools, and Trilobio OS (no-code, GUI-driven protocol design with automatic sample layout, error checking, an automated lab notebook, and LIMS). For developers, Trilobio exposes T-code — the command language of Trilobots — through the open-source Python `tcode-api` package, which drives a Trilobot fleet via a local T-code Servicer and integrates third-party lab devices. Founded in 2021 in San Francisco by Roya Amini-Naieni and Maximilian Schommer; backed by Initialized Capital, Argon Ventures, and Lowercarbon Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trilobio.png
layout: provider
modified: '2026-07-21'
name: Trilobio
nav: Providers
network: true
overview: 'Trilobio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Lab Automation, Biotechnology, and Life Sciences.


  Trilobio''s developer surface includes documentation, getting-started guide, API reference, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 28
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    - against: base
      contribution: -0.58
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 30.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 64.4
    discoverability: 73.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 30.2
  provenance:
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trilobio/trilobio-2026-09-02T164229.png
security:
- kind: authentication
  name: Trilobio Authentication
  slug: trilobio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Trilobio Domain Security
  slug: trilobio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: trilobio-connect-fleet
  slug: trilobio-connect-fleet
  url: https://artifacts.apis.io/trilobio/skills/trilobio-connect-fleet.md
slug: trilobio
tags:
- Company
- Frontier Tech
- Lab Automation
- Biotechnology
- Life Sciences
- Robotics
- Synthetic Biology
- Developer API
- Python SDK
website: https://www.trilo.bio/
---
