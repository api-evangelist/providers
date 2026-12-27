---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Grafana Loki HTTP API — 40 documented endpoints for pushing logs (native and OTLP), querying with LogQL over instants and ranges, discovering labels, series, patterns and detected fields, streamin
  name: Loki HTTP API
  slug: loki-http-api
- description: 'Grafana Cloud Logs is the fully managed Grafana Loki service. It serves the same Loki HTTP API on a per-stack host of the form logs-prod-<cluster>.grafana.net, authenticated with HTTP Basic where the '
  name: Grafana Cloud Logs API
  slug: grafana-cloud-logs-api
- description: Grafana Loki reaches MCP clients through the Grafana Labs MCP servers, which register a Loki tool family (query_loki_logs, list_loki_label_names, list_loki_label_values, query_loki_stats, query_loki_p
  name: Grafana MCP Server — Loki tools
  slug: grafana-mcp-loki-tools
artifact_total: 18
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://grafana.com/blog/index.xml
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/grafana/loki/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://grafana.com/oss/loki/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://grafana.com/docs/loki/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://grafana.com/docs/loki/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://grafana.com/docs/loki/latest/reference/loki-http-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://grafana.com/docs/loki/latest/get-started/
- group: operate
  title: ''
  type: Support
  url: https://community.grafana.com/
- group: company
  title: ''
  type: Blog
  url: https://grafana.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grafana
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/grafana/loki
- group: commercial
  title: ''
  type: Pricing
  url: https://grafana.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://grafana.com/auth/sign-up/create-user
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grafana.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grafana.com/legal/privacy-policy/
- group: auth
  title: Grafana Labs security advisories and vulnerability disclosure
  type: Security
  url: https://grafana.com/security/
- group: auth
  title: 'Grafana Labs security compliance: ISO 27001, SOC 2 Type 2, PCI DSS, GDPR, CSA STAR, FedRAMP High'
  type: Compliance
  url: https://grafana.com/legal/security-compliance/
- group: auth
  href: https://artifacts.apis.io/grafana-loki/security/grafana-loki-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/grafana-loki-trust-center.yml
- group: operate
  title: Grafana Cloud Status
  type: StatusPage
  url: https://status.grafana.com/
- group: operate
  href: https://artifacts.apis.io/grafana-loki/lifecycle/grafana-loki-lifecycle.yml
  title: Loki deprecated endpoints and upgrade guide
  type: Deprecation
  url: lifecycle/grafana-loki-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/grafana-loki/lifecycle/grafana-loki-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grafana-loki-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/grafana-loki/changelog/grafana-loki-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/grafana-loki-changelog.yml
- group: other
  href: https://artifacts.apis.io/grafana-loki/grpc/grafana-loki-push.proto
  title: ''
  type: Protobuf
  url: grpc/grafana-loki-push.proto
- group: auth
  href: https://artifacts.apis.io/grafana-loki/authentication/grafana-loki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grafana-loki-authentication.yml
- group: auth
  href: https://artifacts.apis.io/grafana-loki/scopes/grafana-loki-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/grafana-loki-scopes.yml
- group: design
  href: https://artifacts.apis.io/grafana-loki/conventions/grafana-loki-conventions.yml
  title: ''
  type: Conventions
  url: conventions/grafana-loki-conventions.yml
- group: design
  href: https://artifacts.apis.io/grafana-loki/conventions/grafana-loki-conventions.yml
  title: Retry, idempotency and reversibility semantics
  type: Idempotency
  url: conventions/grafana-loki-conventions.yml
- group: design
  href: https://artifacts.apis.io/grafana-loki/errors/grafana-loki-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grafana-loki-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/grafana-loki/rate-limits/grafana-loki-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grafana-loki-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grafana-loki/plans/grafana-loki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grafana-loki-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/grafana-loki/packages/grafana-loki-packages.yml
  title: ''
  type: Packages
  url: packages/grafana-loki-packages.yml
- group: build
  href: https://artifacts.apis.io/grafana-loki/packages/grafana-loki-packages.yml
  title: First-party libraries and distributions (Go push contract module, Helm charts, images)
  type: SDKs
  url: packages/grafana-loki-packages.yml
- group: build
  href: https://artifacts.apis.io/grafana-loki/cli/grafana-loki-cli.yml
  title: LogCLI
  type: CLI
  url: cli/grafana-loki-cli.yml
- group: start
  href: https://artifacts.apis.io/grafana-loki/sandbox/grafana-loki-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/grafana-loki-sandbox.yml
- group: design
  href: https://artifacts.apis.io/grafana-loki/data-model/grafana-loki-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grafana-loki-data-model.yml
- group: design
  href: https://artifacts.apis.io/grafana-loki/conformance/grafana-loki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grafana-loki-conformance.yml
- group: auth
  href: https://artifacts.apis.io/grafana-loki/security/grafana-loki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grafana-loki-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/grafana-loki/security/grafana-loki-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grafana-loki-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/grafana-loki/well-known/grafana-loki-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grafana-loki-well-known.yml
- group: agent
  href: https://artifacts.apis.io/grafana-loki/llms/grafana-loki-llms.txt
  title: grafana.com/llms.txt (Grafana Labs site-wide, saved verbatim)
  type: LLMsTxt
  url: llms/grafana-loki-llms.txt
- group: agent
  href: https://artifacts.apis.io/grafana-loki/skills/_index.yml
  title: Grafana Loki agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/grafana-loki/skills/grafana-loki-query-logs.md
  title: Query logs from Grafana Loki
  type: AgentSkill
  url: skills/grafana-loki-query-logs.md
- group: agent
  href: https://artifacts.apis.io/grafana-loki/skills/grafana-loki-push-logs.md
  title: Push logs into Grafana Loki
  type: AgentSkill
  url: skills/grafana-loki-push-logs.md
- group: agent
  href: https://artifacts.apis.io/grafana-loki/skills/grafana-loki-delete-logs.md
  title: Delete logs from Grafana Loki and cancel within the window
  type: AgentSkill
  url: skills/grafana-loki-delete-logs.md
- group: agent
  href: https://artifacts.apis.io/grafana-loki/skills/grafana-loki-manage-alerting-rules.md
  title: Manage Loki alerting and recording rules
  type: AgentSkill
  url: skills/grafana-loki-manage-alerting-rules.md
- group: commercial
  href: https://artifacts.apis.io/grafana-loki/terms/grafana-loki-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grafana-loki-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grafana-loki/compliance/grafana-loki-compliance.yml
  title: ''
  type: Attestations
  url: compliance/grafana-loki-compliance.yml
- group: other
  href: https://artifacts.apis.io/grafana-loki/eligibility/grafana-loki-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grafana-loki-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grafana-loki/ai-preferences/grafana-loki-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grafana-loki-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grafana-loki/data-license/grafana-loki-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grafana-loki-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/grafana/grafana-loki-datasource
created: '2026-08-27'
description: Grafana Loki is Grafana Labs' open source log aggregation system — "like Prometheus, but for logs." Rather than full-text indexing log contents, Loki indexes only a small set of labels per log stream and stores the compressed lines in object storage, which is what makes it cheap to run at scale. It is queried with LogQL, a Prometheus-inspired query language, over an HTTP API that covers ingestion, querying, label and pattern discovery, live tailing over WebSocket, a Prometheus-compatible ruler for alerting and recording rules, and a cancellable log deletion API. Loki accepts native pushes and OpenTelemetry OTLP/HTTP logs, publishes proto3 gRPC service definitions for its push and query paths, and ships a first-party CLI (LogCLI), Helm charts, a Kubernetes operator, and Docker images. It is licensed AGPL-3.0 and self-hosted; the same engine is sold as the managed Grafana Cloud Logs service and as the self-managed Grafana Enterprise Logs distribution.
finops:
- has_sources: true
  method: derived
  name: Grafana Loki Finops
  primary_unit: ''
  service_category: ''
  slug: grafana-loki-finops
  template: true
image: https://grafana.com/media/docs/loki/logo-grafana-loki.png
layout: provider
mcp_servers:
- description: 'Grafana Loki does not itself ship an MCP server. The Loki query surface reaches MCP clients through the Grafana Labs MCP servers, which expose Loki as a datasource: the open-source grafana/mcp-grafana'
  name: Grafana MCP server (Loki tools)
  slug: grafana-mcp-server-loki-tools
modified: '2026-10-06'
name: Grafana Loki
nav: Providers
network: true
overview: 'Grafana Loki is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logs, Logging, Log Aggregation, and Observability.


  Grafana Loki''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 44 more developer resources.'
plans:
- name: Grafana Loki Plans Pricing
  plan_count: 3
  slug: grafana-loki-plans-pricing
- name: Grafana Loki Price Estimates
  plan_count: 0
  slug: grafana-loki-price-estimates
random_paper: 36
rate_limits:
- limit_count: 14
  name: Grafana Loki Rate Limits
  slug: grafana-loki-rate-limits
scopes:
- name: Grafana Loki Scopes
  scope_count: 6
  slug: grafana-loki-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 61.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.05
  coverage:
    artifact_dirs: 32
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 80.8
    discoverability: 80.0
    operational_transparency: 78.6
  previous_composite: 66.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grafana-loki/grafana-loki-2026-09-02T145629.png
security:
- kind: authentication
  name: Grafana Loki Authentication
  slug: grafana-loki-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Grafana Loki Domain Security
  slug: grafana-loki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Grafana Loki Vulnerability Disclosure
  slug: grafana-loki-vulnerability-disclosure
  summary_line: Intigriti · contact published
- kind: trust-center
  name: Grafana Loki Trust Center
  slug: grafana-loki-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, PCI DSS, FedRAMP High, GDPR, CSA STAR, EU-US / Swiss-US Data Privacy Framework
skill_count: 5
skills:
- name: go
  slug: grafana-loki-cursor-go-SKILL
  url: https://artifacts.apis.io/grafana-loki/skills/grafana-loki-cursor-go-SKILL.md
- name: grafana-loki-delete-logs
  slug: grafana-loki-delete-logs
  url: https://artifacts.apis.io/grafana-loki/skills/grafana-loki-delete-logs.md
- name: grafana-loki-manage-alerting-rules
  slug: grafana-loki-manage-alerting-rules
  url: https://artifacts.apis.io/grafana-loki/skills/grafana-loki-manage-alerting-rules.md
- name: grafana-loki-push-logs
  slug: grafana-loki-push-logs
  url: https://artifacts.apis.io/grafana-loki/skills/grafana-loki-push-logs.md
- name: grafana-loki-query-logs
  slug: grafana-loki-query-logs
  url: https://artifacts.apis.io/grafana-loki/skills/grafana-loki-query-logs.md
slug: grafana-loki
tags:
- Company
- Logs
- Logging
- Log Aggregation
- Observability
- Monitoring
- Open Source
- LogQL
- OpenTelemetry
- Telemetry
- Kubernetes
- Cloud-Native
website: https://grafana.com/oss/loki/
---
