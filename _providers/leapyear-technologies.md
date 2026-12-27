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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://leapyear.io/
- group: docs
  title: ''
  type: Documentation
  url: https://leapyear-python-docs.readthedocs-hosted.com/en/4.1.1/
- group: docs
  title: ''
  type: APIReference
  url: https://leapyear-python-docs.readthedocs-hosted.com/en/4.1.1/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://leapyear-python-docs.readthedocs-hosted.com/en/4.1.1/tutorial.html
- group: build
  href: https://artifacts.apis.io/leapyear-technologies/packages/leapyear-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/leapyear-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/leapyear-technologies/packages/leapyear-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/leapyear-technologies-packages.yml
- group: auth
  href: https://artifacts.apis.io/leapyear-technologies/authentication/leapyear-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leapyear-technologies-authentication.yml
- group: design
  href: https://artifacts.apis.io/leapyear-technologies/errors/leapyear-technologies-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/leapyear-technologies-error-codes.yml
- group: design
  href: https://artifacts.apis.io/leapyear-technologies/conventions/leapyear-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leapyear-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/leapyear-technologies/lifecycle/leapyear-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leapyear-technologies-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/leapyear-technologies/security/leapyear-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leapyear-technologies-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/leapyear-technologies/llms/leapyear-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leapyear-technologies-llms.txt
- group: other
  title: ''
  type: Acquisition
  url: https://www.snowflake.com/en/blog/snowflake-to-acquire-leapyear/
created: '2026-07-17'
description: 'LeapYear Technologies built an enterprise platform for differentially private analytics and machine learning, letting organizations compute over highly sensitive data and share it across internal silos and external partners with mathematically proven privacy guarantees. LeapYear Core was licensed, self-hosted software rather than a public multi-tenant API: customers ran their own server and reached it through a first-party Python client, with every computation drawing down a quantified privacy exposure budget enforced by the server. Snowflake announced its intent to acquire LeapYear on 2023-02-07 and closed on 2023-02-10 for USD 62.0 million in cash, primarily for talent and developed technology, folding the differential privacy capability into its Global Data Clean Room offering. The company no longer operates independently, leapyear.io is now a Snowflake-controlled redirect, and the only surviving first-party documentation is the Python client API reference on its readthedocs
  host.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leapyear-technologies.png
layout: provider
modified: '2026-07-19'
name: LeapYear Technologies
nav: Providers
network: true
overview: 'LeapYear Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Infrastructure, Differential Privacy, Privacy, and Machine Learning.


  LeapYear Technologies'' developer surface includes documentation, API reference, getting-started guide, authentication, and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leapyear-technologies/leapyear-technologies-2026-07-25T224956.png
security:
- kind: authentication
  name: LeapYear Technologies Authentication
  slug: leapyear-technologies-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LeapYear Technologies Domain Security
  slug: leapyear-technologies-domain-security
  summary_line: no transport/DNS hardening detected
slug: leapyear-technologies
tags:
- Company
- AI Infrastructure
- Differential Privacy
- Privacy
- Machine Learning
- Data Clean Rooms
- Privacy Enhancing Technologies
- Acquired
website: https://leapyear.io/
---
