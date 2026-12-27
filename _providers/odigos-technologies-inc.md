---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/odigos-technologies-inc/plans/odigos-technologies-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/odigos-technologies-inc-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/odigos-technologies-inc/cli/odigos-technologies-inc-cli.yml
  title: ''
  type: CLI
  url: cli/odigos-technologies-inc-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.odigos.io
- group: agent
  href: https://artifacts.apis.io/odigos-technologies-inc/llms/odigos-technologies-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odigos-technologies-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/odigos-technologies-inc/well-known/odigos-technologies-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odigos-technologies-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/odigos-technologies-inc/hosts/odigos-technologies-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/odigos-technologies-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/odigos-technologies-inc/vendors/odigos-technologies-inc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/odigos-technologies-inc-vendors.yml
- group: build
  href: https://artifacts.apis.io/odigos-technologies-inc/packages/odigos-technologies-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/odigos-technologies-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/odigos-technologies-inc/packages/odigos-technologies-inc-packages.yml
  title: ''
  type: Packages
  url: packages/odigos-technologies-inc-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://odigos.io/security
- group: auth
  href: https://artifacts.apis.io/odigos-technologies-inc/security/odigos-technologies-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/odigos-technologies-inc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/odigos-technologies-inc/security/odigos-technologies-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odigos-technologies-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odigos.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.odigos.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.odigos.io/quickstart/introduction
- group: company
  title: ''
  type: Blog
  url: https://odigos.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://odigos.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.odigos.io/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/odigos-io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odigos-privacy-policy.s3.us-east-2.amazonaws.com/Odigos+-+Privacy+Policy.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/odigoss
- group: other
  title: ''
  type: X
  url: https://x.com/odigosio
- group: company
  title: ''
  type: About
  url: https://odigos.io/about
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.odigos.io
created: '2026-12-23'
description: 'Odigos (Odigos Technologies Inc., a Y Combinator-backed company) builds the Production Context Platform: out-of-process eBPF instrumentation (DeepBPF) that captures functions, arguments and return values across Java, Python, Node.js, Go and .NET without code changes, and exports them as OpenTelemetry to the backends a team already runs. Odigos Enterprise adds multi-cluster administration, database tracing, function-level virtual patching for security response, and an Enterprise MCP server that lets coding agents inspect services, control profiling and request capture rules on running workloads. Its documentation sits behind an Enterprise API-key sign-in.'
image: https://odigos.io/og.png
layout: provider
modified: '2026-12-23'
name: Odigos
nav: Providers
network: true
overview: 'Odigos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, OpenTelemetry, eBPF, and Distributed Tracing.


  Odigos'' developer surface includes CLI, documentation, getting-started guide, engineering blog, pricing, support, and 18 more developer resources.'
plans:
- name: Odigos Plans Pricing
  plan_count: 1
  slug: odigos-technologies-inc-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 23.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Odigos Domain Security
  slug: odigos-technologies-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Odigos Trust Center
  slug: odigos-technologies-inc-trust-center
  summary_line: SOC 2 Type II
slug: odigos-technologies-inc
tags:
- Company
- Observability
- OpenTelemetry
- eBPF
- Distributed Tracing
- Kubernetes
- Application Security
- MCP
website: https://odigos.io
---
