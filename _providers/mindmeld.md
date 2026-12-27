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
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cisco/mindmeld/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/cisco/mindmeld/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.mindmeld.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mindmeld.com/docs/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.mindmeld.com/docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mindmeld.com/docs/userguide/getting_started.html
- group: start
  title: ''
  type: Quickstart
  url: https://www.mindmeld.com/docs/quickstart/00_overview.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cisco/mindmeld
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cisco/mindmeld
- group: company
  title: ''
  type: Blog
  url: https://medium.com/mindmeld
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/cisco/mindmeld/releases
- group: operate
  href: https://artifacts.apis.io/mindmeld/changelog/mindmeld-changelog.yml
  title: MindMeld release history (artifact)
  type: ChangeLog
  url: changelog/mindmeld-changelog.yml
- group: build
  href: https://artifacts.apis.io/mindmeld/packages/mindmeld-packages.yml
  title: ''
  type: Packages
  url: packages/mindmeld-packages.yml
- group: build
  href: https://artifacts.apis.io/mindmeld/packages/mindmeld-packages.yml
  title: ''
  type: SDKs
  url: packages/mindmeld-packages.yml
- group: agent
  href: https://artifacts.apis.io/mindmeld/well-known/mindmeld-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindmeld-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mindmeld/security/mindmeld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindmeld-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mindmeld/terms/mindmeld-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mindmeld-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/mindmeld/data-license/mindmeld-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mindmeld-data-license.yml
created: '2026-07-17'
description: MindMeld is an open-source conversational-AI platform for building deep-domain voice interfaces and chatbots, originally developed by the GV-backed startup MindMeld (formerly Expect Labs), acquired by Cisco in 2017 and open-sourced in 2019. Distributed as the `mindmeld` Python framework (Apache-2.0), it provides tooling for every step of a modern conversational workflow — domain and intent classification, entity recognition and resolution, and dialogue management — along with reusable application Blueprints for use cases such as food ordering, video discovery, and home-assistant experiences. MindMeld powers the Webex Assistant and other Cisco conversational products.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mindmeld.png
layout: provider
modified: '2026-07-20'
name: MindMeld *
nav: Providers
network: true
overview: 'MindMeld * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conversational AI, Chatbots, and Natural Language Processing.


  MindMeld *''s developer surface includes documentation, getting-started guide, quickstart, engineering blog, changelog, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 17.9
      score: 1.3
      weight: 0.15
    - against: base
      contribution: 1.15
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 13.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.4
    discoverability: 48.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MindMeld * Domain Security
  slug: mindmeld-domain-security
  summary_line: TLSv1.3
slug: mindmeld
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Chatbots
- Natural Language Processing
- Voice Interfaces
- Machine Learning
- Open Source
- Python
website: https://www.mindmeld.com
---
