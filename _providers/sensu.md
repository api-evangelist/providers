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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Sensu Go backend REST API for managing observability resources: checks, events, entities, filters, handlers, mutators, hooks, pipelines, assets, silences, namespaces, roles, role bindings, cluster'
  name: Sensu Go Backend REST API
  slug: sensu-go-backend-rest-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sensu/security/sensu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sensu.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sensu.io/sensu-go/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sensu.io/sensu-go/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sensu.io/sensu-go/latest/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sensu.io/sensu-go/latest/operations/deploy-sensu/install-sensu/
- group: operate
  title: ''
  type: Support
  url: https://discourse.sensu.io
- group: company
  title: ''
  type: Blog
  url: https://sensu.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sensu
- group: commercial
  title: ''
  type: Pricing
  url: https://sensu.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://account.sensu.io/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://account.sensu.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sumologic.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sumologic.com/privacy-statement/
- group: agent
  href: https://artifacts.apis.io/sensu/llms/sensu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensu-llms.txt
created: '2026-07-17'
description: Sensu (Sensu by Sumo Logic) is an observability pipeline that delivers monitoring as code across multi-cloud and hybrid environments. Sensu Go codifies monitoring workflows into declarative, versionable configuration and exposes a backend REST API (core/v2 plus namespaced and cluster-wide enterprise APIs) for managing checks, events, entities, filters, handlers, mutators, pipelines, assets, silences, roles, and users. It integrates with Nagios, StatsD, Telegraf, and Prometheus, automates registration and de-registration of servers, containers, services, and functions, and drives self-healing and automated diagnosis from bare metal to Kubernetes. The platform ships the sensuctl command-line interface, an open-source Go codebase, and role-based access control, with JWT access tokens and persistent API keys for authentication and OIDC single sign-on for operators.
image: https://sensu.io/img/sensu-logo.png
layout: provider
modified: '2026-07-21'
name: Sensu
nav: Providers
network: true
overview: 'Sensu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monitoring, Observability, Infrastructure, and DevOps.


  Sensu''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 8 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 33.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.17
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 34.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sensu/sensu-2026-09-02T154919.png
security:
- kind: authentication
  name: Sensu Authentication
  slug: sensu-authentication
  summary_line: http/apiKey/openIdConnect · 3 schemes
- kind: domain-security
  name: Sensu Domain Security
  slug: sensu-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sensu
tags:
- Company
- Monitoring
- Observability
- Infrastructure
- DevOps
- Metrics
- Event
- Alerting
- Monitoring as Code
- Kubernetes
website: https://sensu.io
---
