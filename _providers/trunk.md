---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Trunk Agentic Access
  operation_count: 16
  slug: trunk-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- description: CI test-result ingestion surface. The trunk-analytics-cli (and the trunk-io/analytics-uploader GitHub Action) uploads JUnit XML, Bazel BEP, and XCResult test reports to Trunk for flaky-test detection,
  name: Trunk Test Uploads (Analytics CLI)
  slug: test-uploads-api
- description: Svix-powered outbound webhooks for subscribing to Flaky Tests events (test_case.status_changed, test_case.monitor_status_changed, test_case.investigation_completed) and Merge Queue events (pull_reques
  name: Trunk Webhooks
  slug: webhooks-api
- description: Meta-linter and static analysis manager exposed through the trunk CLI and a local daemon (no public REST API). Commands include trunk init, trunk check, and trunk check --all; it hermetically installs
  name: Trunk Code Quality CLI
  slug: code-quality-cli
- baseURL: https://api.trunk.io/v1
  baseurl_source: declared
  description: Query Flaky Tests state and link tickets.
  name: Trunk Flaky Tests API
  slug: trunk-flaky-tests-api
- baseURL: https://api.trunk.io/v1
  baseurl_source: declared
  description: Control the Trunk Merge Queue.
  name: Trunk Merge Queue API
  slug: trunk-merge-queue-api
artifact_total: 19
asyncapis:
- description: ''
  name: Trunk Webhooks
  slug: trunk-webhooks
collections:
- collection_type: open
  name: Trunk Flaky Tests API
  slug: open-trunk-flaky-tests-api
- collection_type: open
  name: Trunk API
  slug: open-trunk-io
- collection_type: open
  name: Trunk Flaky Tests Merge Queue API
  slug: open-trunk-merge-queue-api
common:
- group: agent
  href: https://artifacts.apis.io/trunk/mcp/trunk-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/trunk-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/trunk/capabilities/trunk-capability-edges.yml
  title: Trunk Business Capability Map
  type: CapabilityMap
  url: capabilities/trunk-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://trunk.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trunk.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trunk-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trunkhq
- group: company
  title: ''
  type: Blog
  url: https://trunk.io/feed.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trunk.io/legal/terms
- group: auth
  href: https://artifacts.apis.io/trunk/authentication/trunk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trunk-authentication.yml
- group: agent
  href: https://artifacts.apis.io/trunk/agentic-access/trunk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trunk-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/trunk/mcp/trunk-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/trunk-mcp.yml
- group: design
  href: https://artifacts.apis.io/trunk/errors/trunk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trunk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trunk/conventions/trunk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trunk-conventions.yml
- group: design
  href: https://artifacts.apis.io/trunk/data-model/trunk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trunk-data-model.yml
- group: design
  href: https://artifacts.apis.io/trunk/conformance/trunk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trunk-conformance.yml
- group: design
  href: https://artifacts.apis.io/trunk/lifecycle/trunk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trunk-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/trunk/cli/trunk-cli.yml
  title: ''
  type: CLI
  url: cli/trunk-cli.yml
- group: design
  href: https://artifacts.apis.io/trunk/asyncapi/trunk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trunk-webhooks.yml
- group: other
  href: https://artifacts.apis.io/trunk/overlays/trunk-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trunk-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trunk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/trunk/security/trunk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trunk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trunk/security/trunk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trunk-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trunk.io/security
- group: commercial
  href: https://artifacts.apis.io/trunk/plans/trunk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trunk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trunk/rate-limits/trunk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trunk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trunk/finops/trunk-finops.yml
  title: ''
  type: FinOps
  url: finops/trunk-finops.yml
created: '2026-07-17'
description: Trunk builds developer experience and CI reliability tooling. Its platform spans Code Quality (a meta-linter and static analysis manager driven by the trunk CLI), a flake-aware parallel Merge Queue, and Flaky Tests detection / CI Analytics. Test results are uploaded from CI via the Trunk Analytics CLI / GitHub Action, and an HTTP REST API at api.trunk.io exposes Flaky Tests and Merge Queue control plus Svix-powered outbound webhooks. Trunk is a portfolio company of a16z.
finops:
- has_sources: true
  method: generated
  name: Trunk Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: trunk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trunk.png
layout: provider
modified: '2026-08-08'
name: Trunk
nav: Providers
network: true
overview: 'Trunk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Flaky Tests API, Merge Queue API, and 3 more. Tagged areas include Developer Tools, CI/CD, Code Quality, Flaky Tests, and Merge Queue.


  The Trunk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Trunk''s developer surface includes documentation, engineering blog, authentication, CLI, and 22 more developer resources.'
plans:
- name: Trunk Plans Pricing
  plan_count: 3
  slug: trunk-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Trunk Rate Limits
  slug: trunk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Trunk API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: trunk-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.79
  coverage:
    artifact_dirs: 31
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 59.9
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trunk/trunk-2026-06-20T195810.png
security:
- kind: authentication
  name: Trunk Authentication
  slug: trunk-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Trunk Domain Security
  slug: trunk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trunk Vulnerability Disclosure
  slug: trunk-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: Control the merge queue
  slug: trunk-merge-queue-control
  url: https://artifacts.apis.io/trunk/skills/trunk-merge-queue-control.md
- name: Triage flaky tests
  slug: trunk-triage-flaky-tests
  url: https://artifacts.apis.io/trunk/skills/trunk-triage-flaky-tests.md
slug: trunk
tags:
- Developer Tools
- CI/CD
- Code Quality
- Flaky Tests
- Merge Queue
- Test Analytics
- Static Analysis
- Webhook
website: https://trunk.io/
---
