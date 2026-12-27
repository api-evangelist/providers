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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'FlutterSDK API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FlutterSDK API
  slug: fluttersdk-com-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/fluttersdk-com/rules/fluttersdk-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fluttersdk-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fluttersdk-com/vocabulary/fluttersdk-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluttersdk-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/fluttersdk-com/cli/fluttersdk-com-cli.yml
  title: ''
  type: CLI
  url: cli/fluttersdk-com-cli.yml
- group: design
  href: https://artifacts.apis.io/fluttersdk-com/conformance/fluttersdk-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluttersdk-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/fluttersdk-com/hosts/fluttersdk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluttersdk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluttersdk-com/vendors/fluttersdk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluttersdk-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fluttersdk.com/pages/terms
- group: start
  title: ''
  type: SignUp
  url: https://fluttersdk.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fluttersdk.com/pages/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fluttersdk
- group: docs
  title: ''
  type: APIReference
  url: https://fluttersdk.com/dusk/reference/perf-trace
- group: start
  title: ''
  type: GettingStarted
  url: https://fluttersdk.com/dusk/getting-started/installation
- group: auth
  href: https://artifacts.apis.io/fluttersdk-com/security/fluttersdk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluttersdk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluttersdk.com/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC contracts were found on fluttersdk.com or api.fluttersdk.com.
  evidence:
  - status: 200
    url: https://fluttersdk.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FlutterSDK provides a unified ecosystem for Flutter frameworks, AI, cloud, and community. It enables developers to ship applications from first line of code to global deployment on a single platform, offering tools, libraries, and services that streamline cross‑platform development and integration.
image: https://fluttersdk.com/images/og-image.png
layout: provider
modified: '2026-11-08'
name: FlutterSDK
nav: Providers
network: true
overview: 'FlutterSDK is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Cloud IDE, Backend-as-a-Service, DevOps, and Flutter Development.


  The FlutterSDK catalog on APIs.io includes 1 Spectral governance ruleset.


  FlutterSDK''s developer surface includes CLI, signup flow, API reference, getting-started guide, and 10 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: FlutterSDK API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: fluttersdk-com-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 15.1
      score: 13.8
      weight: 0.15
    base: 22.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 22.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fluttersdk-com/fluttersdk-com-2026-12-08T210139.png
security:
- kind: domain-security
  name: FlutterSDK Domain Security
  slug: fluttersdk-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fluttersdk-com
tags:
- Artificial Intelligence
- Cloud IDE
- Backend-as-a-Service
- DevOps
- Flutter Development
website: https://fluttersdk.com/
---
