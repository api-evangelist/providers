---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.relvy.ai/docs/integrations/overview
- group: commercial
  href: https://artifacts.apis.io/relvy-ai/plans/relvy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relvy-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/relvy-ai/conformance/relvy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relvy-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/relvy-ai/hosts/relvy-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relvy-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/relvy-ai/integrations/relvy-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/relvy-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/relvy-ai/packages/relvy-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/relvy-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/relvy-ai/packages/relvy-ai-packages.yml
  title: ''
  type: Packages
  url: packages/relvy-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/relvy-ai/security/relvy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relvy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.relvy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.relvy.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.relvy.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.relvy.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Relvy-AI
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Relvy-AI/relvyai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.relvy.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.relvy.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.relvy.ai/privacy-policy
created: '2026-12-23'
description: 'Relvy AI (Relvy AI Labs, Inc., founded 2024 in the San Francisco Bay Area, Y Combinator backed) builds an AI on-call engineer that executes plain-language runbooks for incident response: when an alert fires it queries logs, metrics, APM traces, dashboards, events and code across Datadog, New Relic, Grafana, Prometheus, Elasticsearch, OpenSearch, CloudWatch, Splunk, Sentry, PagerDuty and GitHub, and records each investigation in a notebook for human review. It is sold as Relvy Cloud (SOC 2 Type II) or self-hosted via Helm charts, with a Docker Compose trial. Relvy does not publish a public API of its own; it consumes customer tools and lets customers connect any REST API or MCP server as a data source.'
image: https://www.relvy.ai/RelvyAI.png
layout: provider
modified: '2026-12-23'
name: Relvy AI
nav: Providers
network: true
overview: 'Relvy AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Incident Response, On-Call, and Observability.


  Relvy AI''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Relvy AI Plans Pricing
  plan_count: 2
  slug: relvy-ai-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 22.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relvy AI Domain Security
  slug: relvy-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: relvy-ai
tags:
- Company
- Artificial Intelligence
- Incident Response
- On-Call
- Observability
- Site Reliability Engineering
- Runbooks
- AI Agents
website: https://www.relvy.ai/
---
