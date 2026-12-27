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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/silklabs/silk/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/silklabs/silk/blob/master/docs/code-of-conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/silklabs/silk/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/silklabs/silk/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://silklabs.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silklabs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/silklabs/silk
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/silklabs/silk/tree/master/docs/tutorial
- group: build
  href: https://artifacts.apis.io/silk-labs/packages/silk-labs-packages.yml
  title: ''
  type: Packages
  url: packages/silk-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/silk-labs/packages/silk-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/silk-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/silk-labs/cli/silk-labs-cli.yml
  title: ''
  type: CLI
  url: cli/silk-labs-cli.yml
- group: agent
  href: https://artifacts.apis.io/silk-labs/llms/silk-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silk-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/silk-labs/security/silk-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silk-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/silk-labs/data-license/silk-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/silk-labs-data-license.yml
created: '2026-07-17'
description: Silk Labs was an on-device artificial intelligence startup founded in 2015 by former Mozilla CTO Andreas Gal together with Chris Jones and Michael Vines, a team drawn from Mozilla's Firefox OS effort. The company's open-source Silk platform layered a Node.js runtime on Android so developers could build Internet of Things applications entirely in JavaScript, and it later shipped work on the "Sense" AI home camera focused on running real-time visual and audio recognition directly on the device. Silk Labs was backed by investors including 500 Global and was acquired by Apple in November 2018, after which it ceased independent operations; the silklabs.com domain is now parked on Apple nameservers. Its open-source Silk code, GitHub organization, and npm packages remain publicly available and are captured in this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/silk-labs.png
layout: provider
modified: '2026-07-21'
name: Silk Labs
nav: Providers
network: true
overview: 'Silk Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, IoT, and On-Device AI.


  Silk Labs'' developer surface includes documentation, CLI, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    - against: base
      contribution: 2.83
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 11.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 40.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silk-labs/silk-labs-2026-09-02T155516.png
security:
- kind: domain-security
  name: Silk Labs Domain Security
  slug: silk-labs-domain-security
  summary_line: no transport/DNS hardening detected
slug: silk-labs
tags:
- Company
- Artificial Intelligence
- Machine Learning
- IoT
- On-Device AI
- JavaScript
- Open Source
- SDK
- Computer Vision
website: https://silklabs.com
---
