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
- group: company
  title: ''
  type: Website
  url: https://kinvey.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kinvey
- group: build
  href: https://artifacts.apis.io/kinvey/packages/kinvey-packages.yml
  title: ''
  type: Packages
  url: packages/kinvey-packages.yml
- group: build
  href: https://artifacts.apis.io/kinvey/packages/kinvey-packages.yml
  title: ''
  type: SDKs
  url: packages/kinvey-packages.yml
- group: build
  href: https://artifacts.apis.io/kinvey/cli/kinvey-cli.yml
  title: ''
  type: CLI
  url: cli/kinvey-cli.yml
- group: design
  href: https://artifacts.apis.io/kinvey/lifecycle/kinvey-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kinvey-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/kinvey/llms/kinvey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kinvey-llms.txt
- group: auth
  href: https://artifacts.apis.io/kinvey/security/kinvey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinvey-domain-security.yml
created: '2026-07-17'
description: Kinvey was a mobile Backend-as-a-Service (BaaS / mBaaS) platform providing app developers with hosted data storage, user management and authentication, file storage, push notifications, caching/offline sync, and serverless business logic through its Flex (FlexData / FlexFunctions) services. It shipped first-party client SDKs for web, Node.js, iOS/macOS (Swift), Android/Java, Xamarin/.NET, NativeScript, Angular/Ionic, and Cordova/PhoneGap, plus a command-line utility for managing apps, environments, and Flex microservices. Kinvey was acquired by Progress Software; the standalone developer surface has since been retired (kinvey.com redirects into Progress and the GitHub organization was archived in February 2025), though the published SDKs and CLI remain available on their package registries.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kinvey.png
layout: provider
modified: '2026-07-19'
name: Kinvey
nav: Providers
network: true
overview: 'Kinvey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backend-as-a-Service, BaaS, Mobile, and SDK.


  Kinvey''s developer surface includes CLI and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.71
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kinvey Domain Security
  slug: kinvey-domain-security
  summary_line: DMARC
slug: kinvey
tags:
- Company
- Backend-as-a-Service
- BaaS
- Mobile
- SDK
- Serverless
- Data Storage
- Authentication
- Push Notifications
website: https://kinvey.com/
---
