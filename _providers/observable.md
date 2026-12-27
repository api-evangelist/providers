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
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://observablehq.com
- group: docs
  title: ''
  type: Documentation
  url: https://observablehq.com/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://observablehq.com/framework/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://observablehq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://observablehq.com/blog
- group: operate
  title: ''
  type: Support
  url: https://talk.observablehq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/observablehq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://observablehq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://observablehq.com/privacy-policy
- group: operate
  href: https://artifacts.apis.io/observable/changelog/observable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/observable-changelog.yml
- group: build
  href: https://artifacts.apis.io/observable/packages/observable-packages.yml
  title: ''
  type: Packages
  url: packages/observable-packages.yml
- group: build
  href: https://artifacts.apis.io/observable/packages/observable-packages.yml
  title: ''
  type: SDKs
  url: packages/observable-packages.yml
- group: build
  href: https://artifacts.apis.io/observable/cli/observable-cli.yml
  title: ''
  type: CLI
  url: cli/observable-cli.yml
- group: agent
  href: https://artifacts.apis.io/observable/llms/observable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/observable-llms.txt
- group: design
  href: https://artifacts.apis.io/observable/conformance/observable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/observable-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://observablehq.com/security
- group: auth
  href: https://artifacts.apis.io/observable/security/observable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/observable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/observable/security/observable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/observable-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://observablehq.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/observable/security/observable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/observable-domain-security.yml
created: '2026-07-17'
description: Observable is a data-exploration, analysis, and visualization platform that helps data analysts and their cross-functional stakeholders make sense of data. Its products include Observable Canvases (a collaborative, canvas-based data-exploration tool) and Observable Notebooks (reactive JavaScript notebooks for building interactive data visualizations with code). Observable also creates and maintains widely used open-source visualization tooling — D3.js, Observable Plot, Observable Framework, Observable Inputs, and the reactive Observable runtime — published as first-party npm packages. Backed by Menlo Ventures.
image: https://github.com/observablehq.png
layout: provider
modified: '2026-07-20'
name: Observable
nav: Providers
network: true
overview: 'Observable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Visualization, Data Analysis, Business Intelligence, and Notebooks.


  Observable''s developer surface includes documentation, getting-started guide, pricing, engineering blog, support, changelog, CLI, and 13 more developer resources.'
random_paper: 21
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 27.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 30.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/observable/observable-2026-08-07T185913.png
security:
- kind: domain-security
  name: Observable Domain Security
  slug: observable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Observable Vulnerability Disclosure
  slug: observable-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Observable Trust Center
  slug: observable-trust-center
  summary_line: SOC 2 Type 2
slug: observable
tags:
- Company
- Data Visualization
- Data Analysis
- Business Intelligence
- Notebooks
- Dashboards
- Developer Tools
- JavaScript
- D3
website: https://observablehq.com
---
