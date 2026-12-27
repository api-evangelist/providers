---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Highlight (highlight.io) Agentic Access
  operation_count: 5
  slug: highlight-io-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 5
apis:
- description: Internal GraphQL API that powers the Highlight dashboard at `https://pri.highlight.io`. Used to list, search, and manage workspaces, projects, sessions, errors, logs, traces, dashboards, alerts, and i
  name: Highlight Private GraphQL API
  slug: highlight-private-graphql-api
- description: Outbound webhooks delivered when Highlight alerts fire. POST JSON payload to a customer-supplied URL with alert metadata (name, type, count), error/session/log/metric context, project routing, and act
  name: Highlight Webhooks API
  slug: highlight-webhooks-api
- description: Self-hosted deployment of the open-source Highlight stack. Three tiers — Dev (single-host docker-compose), Hobby (single-host Docker for low-volume production), and Enterprise (Kubernetes with horizon
  name: Highlight Self-Hosted Deployment
  slug: highlight-self-hosted-api
- baseURL: https://otel.highlight.io
  baseurl_source: spec
  description: OpenTelemetry log ingestion
  name: Highlight (highlight.io) Logs API
  phrasing_intents:
  - id: exportLogs
    intent: Send OpenTelemetry logs over OTLP
    question: How do I send structured logs from my application to Highlight?
  phrasing_ops: 1
  slug: highlight-io-logs-api
- baseURL: https://otel.highlight.io
  baseurl_source: spec
  description: OpenTelemetry metric ingestion (beta)
  name: Highlight (highlight.io) Metrics API
  phrasing_intents:
  - id: exportMetrics
    intent: Send OpenTelemetry metric data
    question: How do I send gauge, sum and histogram metrics to Highlight?
  phrasing_ops: 1
  slug: highlight-io-metrics-api
- baseURL: https://pub.highlight.io
  baseurl_source: spec
  description: Browser session ingestion mutations
  name: Highlight (highlight.io) Sessions API
  phrasing_intents:
  - id: executePublicGraphMutation
    intent: Send session replay payloads to Highlight
    question: How does the browser SDK send DOM snapshots and console logs for session replay?
  phrasing_ops: 1
  slug: highlight-io-sessions-api
- baseURL: https://otel.highlight.io
  baseurl_source: spec
  description: OpenTelemetry trace ingestion
  name: Highlight (highlight.io) Traces API
  phrasing_intents:
  - id: exportTraces
    intent: Submit OpenTelemetry spans to Highlight
    question: How do I send distributed traces from my backend to Highlight?
  phrasing_ops: 1
  slug: highlight-io-traces-api
arazzos:
- description: Record a backend error as an OTLP error span and a matching error log so Highlight groups it into an error group.
  name: Highlight Backend Error Report
  slug: highlight-io-backend-error-report-workflow
- description: Mark the backend as set up for a project, then push backend errors and logs against a session secure id.
  name: Highlight Backend Session Payload
  slug: highlight-io-backend-session-payload-workflow
- description: Initialize a browser session, identify its user, then push a recording payload using the returned session secure id.
  name: Highlight Browser Session Lifecycle
  slug: highlight-io-browser-session-lifecycle-workflow
- description: Export traces, then logs, then metrics for the same project and trace so backend signals correlate in Highlight.
  name: Highlight Correlated Backend Telemetry Export
  slug: highlight-io-correlated-backend-telemetry-export-workflow
- description: Open a browser session and push a payload of frontend errors so Highlight groups them against the replay.
  name: Highlight Frontend Error Capture
  slug: highlight-io-frontend-error-capture-workflow
- description: Open a session, push a frontend error, then push a backend error keyed to the same session so both group against one replay.
  name: Highlight Fullstack Error Correlation
  slug: highlight-io-fullstack-error-correlation-workflow
- description: Open a browser session, then emit a backend OTLP span tagged with that session id so frontend replay and backend trace correlate.
  name: Highlight Fullstack Session Correlation
  slug: highlight-io-fullstack-session-correlation-workflow
- description: Submit a batch of OTLP logs and then a batch of OTLP metrics for the same Highlight project in one pass.
  name: Highlight Logs and Metrics Batch
  slug: highlight-io-logs-and-metrics-batch-workflow
- description: Open a session, attach searchable session properties, then record end-user feedback against that session.
  name: Highlight Session Feedback Capture
  slug: highlight-io-session-feedback-capture-workflow
- description: Open a session, attach track-event properties to it, then flush a recording payload.
  name: Highlight Session Track Event
  slug: highlight-io-session-track-event-workflow
artifact_total: 62
collections:
- collection_type: postman
  name: Highlight OTLP Logs API
  slug: postman-highlight-otlp-logs-api
- collection_type: postman
  name: Highlight OTLP Metrics API
  slug: postman-highlight-otlp-metrics-api
- collection_type: postman
  name: Highlight OTLP Traces API
  slug: postman-highlight-otlp-traces-api
- collection_type: postman
  name: Highlight Session Ingestion API
  slug: postman-highlight-session-ingestion-api
- collection_type: open
  name: Highlight OTLP Logs API
  slug: open-highlight-io-logs-api
- collection_type: open
  name: Highlight OTLP Logs Metrics API
  slug: open-highlight-io-metrics-api
- collection_type: open
  name: Highlight OTLP Logs Sessions API
  slug: open-highlight-io-sessions-api
- collection_type: open
  name: Highlight OTLP Logs Traces API
  slug: open-highlight-io-traces-api
- collection_type: open
  name: Highlight OTLP Logs Webhooks API
  slug: open-highlight-io-webhooks-api
- collection_type: open
  name: Highlight OTLP Logs API
  slug: open-highlight-otlp-logs-api
- collection_type: open
  name: Highlight OTLP Metrics API
  slug: open-highlight-otlp-metrics-api
- collection_type: open
  name: Highlight OTLP Traces API
  slug: open-highlight-otlp-traces-api
- collection_type: open
  name: Highlight Session Ingestion API
  slug: open-highlight-session-ingestion-api
- collection_type: open
  name: Highlight Webhooks API
  slug: open-highlight-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/highlight-io/capabilities/highlight-io-capability-edges.yml
  title: Highlight (highlight.io) Business Capability Map
  type: CapabilityMap
  url: capabilities/highlight-io-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://highlight.io
- group: agent
  href: https://artifacts.apis.io/highlight-io/agentic-access/highlight-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/highlight-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/highlight-io/security/highlight-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highlight-io-domain-security.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/highlight-highlightio/overview
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-backend-error-report-workflow.yml
  title: Highlight Backend Error Report
  type: Arazzo
  url: arazzo/highlight-io-backend-error-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-backend-session-payload-workflow.yml
  title: Highlight Backend Session Payload
  type: Arazzo
  url: arazzo/highlight-io-backend-session-payload-workflow.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-browser-session-lifecycle-workflow.yml
  title: Highlight Browser Session Lifecycle
  type: Arazzo
  url: arazzo/highlight-io-browser-session-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-correlated-backend-telemetry-export-workflow.yml
  title: Highlight Correlated Backend Telemetry Export
  type: Arazzo
  url: arazzo/highlight-io-correlated-backend-telemetry-export-workflow.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-frontend-error-capture-workflow.yml
  title: Highlight Frontend Error Capture
  type: Arazzo
  url: arazzo/highlight-io-frontend-error-capture-workflow.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-fullstack-error-correlation-workflow.yml
  title: Highlight Fullstack Error Correlation
  type: Arazzo
  url: arazzo/highlight-io-fullstack-error-correlation-workflow.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-fullstack-session-correlation-workflow.yml
  title: Highlight Fullstack Session Correlation
  type: Arazzo
  url: arazzo/highlight-io-fullstack-session-correlation-workflow.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-logs-and-metrics-batch-workflow.yml
  title: Highlight Logs and Metrics Batch
  type: Arazzo
  url: arazzo/highlight-io-logs-and-metrics-batch-workflow.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-session-feedback-capture-workflow.yml
  title: Highlight Session Feedback Capture
  type: Arazzo
  url: arazzo/highlight-io-session-feedback-capture-workflow.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/arazzo/highlight-io-session-track-event-workflow.yml
  title: Highlight Session Track Event
  type: Arazzo
  url: arazzo/highlight-io-session-track-event-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.highlight.io
- group: docs
  title: Highlight Docs
  type: Documentation
  url: https://www.highlight.io/docs
- group: start
  title: Welcome to Highlight
  type: GettingStarted
  url: https://www.highlight.io/docs/general/welcome
- group: start
  title: Highlight App Sign-Up
  type: Signup
  url: https://app.highlight.io/sign_up
- group: start
  title: Highlight App
  type: Portal
  url: https://app.highlight.io
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.highlight.io/pricing
- group: other
  title: Customers
  type: CaseStudies
  url: https://www.highlight.io/customers
- group: company
  title: Blog
  type: Blog
  url: https://www.highlight.io/blog
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://www.highlight.io/changelog
- group: operate
  title: Status Page
  type: StatusPage
  url: https://status.highlight.io
- group: operate
  title: Community
  type: Forums
  url: https://www.highlight.io/community
- group: operate
  title: Discord
  type: Forums
  url: https://discord.gg/yxaXEAqgwN
- group: build
  title: Highlight GitHub Repository
  type: SourceCode
  url: https://github.com/highlight/highlight
- group: build
  title: Highlight GitHub Organization
  type: GitHubOrganization
  url: https://github.com/highlight
- group: docs
  title: Hosted vs Self-Hosted
  type: Documentation
  url: https://www.highlight.io/docs/general/company/open-source/hosted-vs-self-hosted
- group: docs
  title: Self-Host (Hobby)
  type: Documentation
  url: https://www.highlight.io/docs/general/company/open-source/self-host-hobby
- group: docs
  title: Self-Host (Enterprise)
  type: Documentation
  url: https://www.highlight.io/docs/general/company/open-source/self-host-enterprise
- group: auth
  title: Compliance
  type: Compliance
  url: https://www.highlight.io/docs/general/company/security-and-privacy/compliance
- group: auth
  title: Security
  type: Security
  url: https://www.highlight.io/docs/general/company/security-and-privacy/security
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.highlight.io/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.highlight.io/privacy
- group: operate
  title: Roadmap
  type: RoadMap
  url: https://www.highlight.io/docs/general/company/general/roadmap
- group: docs
  title: Contributing Guide
  type: Documentation
  url: https://www.highlight.io/docs/general/company/open-source/contributing
- group: build
  title: highlight.run (Browser SDK)
  type: SDKs
  url: https://www.highlight.io/docs/sdk/highlightrun
- group: build
  title: highlight.run on npm
  type: SDKs
  url: https://www.npmjs.com/package/highlight.run
- group: build
  title: '@highlight-run/node'
  type: SDKs
  url: https://www.npmjs.com/package/@highlight-run/node
- group: build
  title: '@highlight-run/next'
  type: SDKs
  url: https://www.npmjs.com/package/@highlight-run/next
- group: build
  title: '@highlight-run/nest'
  type: SDKs
  url: https://www.npmjs.com/package/@highlight-run/nest
- group: build
  title: '@highlight-run/react'
  type: SDKs
  url: https://www.npmjs.com/package/@highlight-run/react
- group: build
  title: '@highlight-run/remix'
  type: SDKs
  url: https://www.npmjs.com/package/@highlight-run/remix
- group: build
  title: '@highlight-run/sveltekit'
  type: SDKs
  url: https://www.npmjs.com/package/@highlight-run/sveltekit
- group: build
  title: '@highlight-run/cloudflare'
  type: SDKs
  url: https://www.npmjs.com/package/@highlight-run/cloudflare
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/highlight/highlight/tree/main/sdk/highlight-go
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/highlight-io/
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://rubygems.org/gems/highlight_io
- group: build
  title: Rust SDK
  type: SDKs
  url: https://github.com/highlight/highlight/tree/main/sdk/highlight-rust
- group: build
  title: Elixir SDK
  type: SDKs
  url: https://github.com/highlight/highlight/tree/main/sdk/highlight-elixir
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/highlight/highlight/tree/main/sdk/highlight-java
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/highlight/highlight-php
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/highlight/highlight/tree/main/sdk/highlight-dotnet
- group: build
  title: React Native SDK (beta)
  type: SDKs
  url: https://github.com/highlight/highlight/tree/main/sdk/highlight-react-native
- group: build
  title: Electron SDK
  type: SDKs
  url: https://github.com/highlight/highlight/tree/main/sdk/highlight-electron
- group: docs
  href: https://artifacts.apis.io/highlight-io/openapi/_original/highlight-otlp-traces-api-openapi.yml
  title: OTLP Traces OpenAPI
  type: OpenAPI
  url: openapi/_original/highlight-otlp-traces-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/highlight-io/openapi/_original/highlight-otlp-logs-api-openapi.yml
  title: OTLP Logs OpenAPI
  type: OpenAPI
  url: openapi/_original/highlight-otlp-logs-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/highlight-io/openapi/_original/highlight-otlp-metrics-api-openapi.yml
  title: OTLP Metrics OpenAPI
  type: OpenAPI
  url: openapi/_original/highlight-otlp-metrics-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/highlight-io/openapi/_original/highlight-session-ingestion-api-openapi.yml
  title: Session Ingestion OpenAPI
  type: OpenAPI
  url: openapi/_original/highlight-session-ingestion-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/highlight-io/openapi/_original/highlight-webhooks-api-openapi.yml
  title: Webhooks OpenAPI
  type: OpenAPI
  url: openapi/_original/highlight-webhooks-api-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/highlight-io/plans/highlight-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/highlight-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/highlight-io/rate-limits/highlight-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/highlight-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/highlight-io/finops/highlight-io-finops.yml
  title: ''
  type: FinOps
  url: finops/highlight-io-finops.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/json-ld/highlight-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/highlight-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/highlight-io/vocabulary/highlight-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/highlight-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/highlight-io/rules/highlight-io-rules.yml
  title: ''
  type: SpectralRules
  url: rules/highlight-io-rules.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/highlightio
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/highlightio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@highlightio
created: '2026-05-25T00:00:00.000Z'
description: Highlight (highlight.io) is the open-source, full-stack monitoring platform — session replay, error monitoring, logging, distributed tracing, and metrics in a single tool. Built on OpenTelemetry, rrweb, and ClickHouse, Highlight correlates server-side spans and logs back to the originating browser session so engineers can move from a customer report to the exact line of code in one click. Available as a hosted SaaS on three commercial tiers (Free / Pay-as-you-go / Business / Enterprise) and as a fully open-source self-hosted deployment (Dev / Hobby / Enterprise) under Apache 2.0.
features:
- Session replay built on rrweb with canvas, iframe, and cross-origin support
- Error monitoring with custom grouping, GitHub-issue linking, sourcemap support, and alerting
- Logging with full-text search, pattern detection, and ClickHouse-backed sub-second queries
- Distributed tracing with OpenTelemetry-native ingestion and waterfall visualization
- Metrics (beta) with dashboards, monitors, and SQL editor
- Native OTLP HTTP/JSON ingestion at otel.highlight.io for traces, logs, and metrics
- Frontend correlation — server spans/logs join the originating browser session via highlight.session_id
- AI-generated session insights and weekly digests
- Webhook destinations for alerts (Error, Session, User, Log, Trace, Metric monitors)
- 25+ first-party integrations including Slack, Discord, Microsoft Teams, GitHub, Jira, Linear, ClickUp, Vercel, LaunchDarkly, Grafana, Amplitude, Mixpanel, Segment
- Browser SDKs for React, Next.js, Remix, Vue, Angular, Gatsby, SvelteKit, Electron, React Native (beta)
- Server SDKs for Node.js, Python, Go, Ruby, Rust, Elixir, Java, PHP, C# .NET
- Hosting provider SDKs for AWS Lambda, Cloudflare Workers, Vercel, Firebase, Azure Functions, GCP
- Privacy controls (`privacySetting: strict | default | none`) with PII redaction
- 100% open source under Apache 2.0 (with separate commercial license for `highlight.io/` and `enterprise/` directories)
- Self-hostable in three tiers — Dev (docker-compose), Hobby (single-host Docker), Enterprise (Kubernetes)
- Powered by ClickHouse, Kafka, OpenTelemetry Collector, and Postgres
- SOC 2 Type II, HIPAA, and ISO 27001 attestations available on the hosted offering
- 9,000+ GitHub stars; active CNCF-style community with 200+ contributors
finops:
- has_sources: true
  method: generated
  name: Highlight (highlight.io) Finops
  primary_unit: session
  service_category: Observability
  slug: highlight-io-finops
  template: false
graphqls:
- description: GraphQL-over-HTTP session replay ingestion endpoint at `https://pub.highlight.io` used by the `highlight.run` browser SDK to upload rrweb DOM snapshots, console/network recording, custom events, ident
  name: Highlight (highlight.io) GraphQL API
  slug: highlight-io-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/highlight-io.png
json_schemas:
- name: Highlight Log Record (OTLP)
  property_count: 8
  slug: highlight-log
- name: Highlight Session
  property_count: 28
  slug: highlight-session
- name: Highlight Trace (OTLP)
  property_count: 1
  slug: highlight-trace
jsonld:
- class_count: 0
  name: Highlight Io Context
  property_count: 8
  slug: highlight-io-context
layout: provider
modified: '2026-09-16'
name: Highlight (highlight.io)
nav: Providers
network: true
overview: 'Highlight (highlight.io) publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Logs API, Metrics API, Sessions API, and 4 more. Tagged areas include Observability, Session Replay, Error Monitoring, APM, and Logging.


  The Highlight (highlight.io) catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Highlight (highlight.io)''s developer surface includes developer portal, documentation, getting-started guide, signup flow, pricing, engineering blog, changelog, and 64 more developer resources.'
plans:
- name: Highlight (highlight.io) Plans Pricing
  plan_count: 6
  slug: highlight-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 7
  name: Highlight (highlight.io) Rate Limits
  slug: highlight-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Highlight (highlight.io) — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: highlight-io-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Highlight (highlight.io) API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 5
  slug: highlight-io-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 27.3
    contract_quality: 63.2
    developer_ergonomics: 45.3
    discoverability: 62.5
    operational_transparency: 59.5
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/highlight-io/highlight-io-2026-06-20T182728.png
security:
- kind: domain-security
  name: Highlight (highlight.io) Domain Security
  slug: highlight-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: highlight-io
tags:
- Observability
- Session Replay
- Error Monitoring
- APM
- Logging
- Tracing
- OpenTelemetry
- Open Source
- Frontend Monitoring
- Full Stack Monitoring
website: https://highlight.io
---
