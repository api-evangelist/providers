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
  - '{''url'': ''https://otterize.com/'', ''status'': 302, ''note'': ''declared website redirects to https://www.cyera.com/ — a different registrable domain (otterize.com -> cyera.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: three_quarters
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://otterize.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.otterize.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.otterize.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.otterize.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/otterize
- group: operate
  title: ''
  type: Support
  url: https://joinslack.otterize.com
- group: build
  href: https://artifacts.apis.io/otterize/packages/otterize-packages.yml
  title: ''
  type: Packages
  url: packages/otterize-packages.yml
- group: build
  href: https://artifacts.apis.io/otterize/cli/otterize-cli.yml
  title: ''
  type: CLI
  url: cli/otterize-cli.yml
- group: operate
  href: https://artifacts.apis.io/otterize/changelog/otterize-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/otterize-changelog.yml
- group: auth
  href: https://artifacts.apis.io/otterize/authentication/otterize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/otterize-authentication.yml
- group: auth
  href: https://artifacts.apis.io/otterize/security/otterize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otterize-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/otterize/llms/otterize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otterize-llms.txt
created: '2026-07-17'
description: 'Otterize is an open-source, Kubernetes-native platform for intent-based access control (IBAC). Application teams declare which services need to talk to which other services using ClientIntents, and Otterize automatically calculates, provisions, and enforces the underlying access controls: Kubernetes NetworkPolicies, AWS/GCP/Azure IAM, Istio Authorization Policies, Kafka ACLs, and MySQL/PostgreSQL grants. It ships three open-source operators (intents operator, credentials operator, network mapper) deployed via Helm, a Go CLI, and a managed Otterize Cloud. Its developer surface is the CLI, Kubernetes Custom Resources, and Helm/Terraform tooling rather than a public REST API. Otterize was surfaced as an Index Ventures portfolio company; otterize.com now redirects to Cyera following acquisition, while the open-source components, documentation, and CLI remain live.'
image: https://avatars.githubusercontent.com/otterize
layout: provider
modified: '2026-07-20'
name: Otterize
nav: Providers
network: true
overview: 'Otterize is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Kubernetes, Access Control, and Cloud Native Security.


  Otterize''s developer surface includes documentation, getting-started guide, support, CLI, changelog, authentication, and 6 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 18.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/otterize/otterize-2026-08-07T191031.png
security:
- kind: authentication
  name: Otterize Authentication
  slug: otterize-authentication
  summary_line: oauth2/apiKey · 3 schemes
- kind: domain-security
  name: Otterize Domain Security
  slug: otterize-domain-security
  summary_line: TLSv1.3 · DMARC
slug: otterize
tags:
- Company
- Business Applications
- Kubernetes
- Access Control
- Cloud Native Security
- Zero Trust
- DevSecOps
- Identity and Access Management
- Open Source
website: https://otterize.com/
---
