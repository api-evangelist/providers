---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: WarpBuild Agentic Access
  operation_count: 12
  slug: warpbuild-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- description: Protobuf service definitions (Process and Filesystem services) published in WarpBuild's open-source warpbuild-agent repository under pkg/sandboxspec, used by the agent that runs inside WarpBuild sandb
  name: WarpBuild Sandbox Agent gRPC
  slug: warpbuild-sandbox-agent-grpc
- baseURL: https://api.warpbuild.com/api/v1
  baseurl_source: declared
  description: The v1 Runner Images API from WarpBuild, for v1 runner images.
  name: WarpBuild v1 Runner Images API
  slug: warpbuild-v1-runner-images-api
- baseURL: https://api.warpbuild.com/api/v1
  baseurl_source: declared
  description: The v1 Runners API from WarpBuild, for v1 runners.
  name: WarpBuild v1 Runners API
  slug: warpbuild-v1-runners-api
- baseURL: https://api.warpbuild.com/api/v1
  baseurl_source: declared
  description: The v1 Stacks API from WarpBuild, for v1 stacks.
  name: WarpBuild v1 Stacks API
  slug: warpbuild-v1-stacks-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/warpbuild/agentic-access/warpbuild-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warpbuild-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/warpbuild/plans/warpbuild-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warpbuild-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/warpbuild/rules/warpbuild-rules.yml
  title: ''
  type: Spectral
  url: rules/warpbuild-rules.yml
- group: design
  href: https://artifacts.apis.io/warpbuild/vocabulary/warpbuild-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/warpbuild-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/warpbuild/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/warpbuild/data-model/warpbuild-data-model.yml
  title: ''
  type: DataModel
  url: data-model/warpbuild-data-model.yml
- group: build
  href: https://artifacts.apis.io/warpbuild/cli/warpbuild-cli.yml
  title: ''
  type: CLI
  url: cli/warpbuild-cli.yml
- group: operate
  href: https://artifacts.apis.io/warpbuild/changelog/warpbuild-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/warpbuild-changelog.yml
- group: design
  href: https://artifacts.apis.io/warpbuild/conventions/warpbuild-conventions.yml
  title: ''
  type: Conventions
  url: conventions/warpbuild-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.warpbuild.com/
- group: auth
  href: https://artifacts.apis.io/warpbuild/authentication/warpbuild-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warpbuild-authentication.yml
- group: design
  href: https://artifacts.apis.io/warpbuild/lifecycle/warpbuild-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/warpbuild-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/warpbuild/errors/warpbuild-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/warpbuild-problem-types.yml
- group: design
  href: https://artifacts.apis.io/warpbuild/conformance/warpbuild-conformance.yml
  title: ''
  type: Conformance
  url: conformance/warpbuild-conformance.yml
- group: other
  href: https://artifacts.apis.io/warpbuild/overlays/warpbuild-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/warpbuild-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/warpbuild/llms/warpbuild-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warpbuild-llms.txt
- group: agent
  href: https://artifacts.apis.io/warpbuild/well-known/warpbuild-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/warpbuild-well-known.yml
- group: other
  href: https://artifacts.apis.io/warpbuild/hosts/warpbuild-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/warpbuild-hosts.yml
- group: build
  href: https://artifacts.apis.io/warpbuild/integrations/warpbuild-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/warpbuild-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/warpbuild/vendors/warpbuild-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/warpbuild-vendors.yml
- group: build
  href: https://artifacts.apis.io/warpbuild/packages/warpbuild-packages.yml
  title: ''
  type: Packages
  url: packages/warpbuild-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.warpbuild.com/glossary/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://www.warpbuild.com/glossary/sdk
- group: auth
  href: https://artifacts.apis.io/warpbuild/security/warpbuild-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/warpbuild-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/warpbuild/security/warpbuild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warpbuild-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.warpbuild.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.warpbuild.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.warpbuild.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.warpbuild.com/docs/ci/quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.warpbuild.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.warpbuild.com/docs/ci/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WarpBuilds
- group: commercial
  title: ''
  type: Pricing
  url: https://www.warpbuild.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.warpbuild.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.warpbuild.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.warpbuild.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.warpbuild.com/
- group: company
  title: ''
  type: About
  url: https://www.warpbuild.com/about
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/WarpBuilds
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/warpbuild/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.warpbuild.com/llms.txt
created: '2026-12-24'
description: WarpBuild provides managed GitHub Actions runners that it positions as a drop-in replacement for GitHub-hosted runners, running Linux x86 and arm64, macOS and Windows jobs faster and at lower cost. Its CI platform also includes Docker builders, Docker layer caching, an Actions cache, snapshot and persistent runners, and Bring Your Own Cloud deployment into a customer's own AWS, GCP or Azure account. An HTTP API authenticated with API keys exposes billing reports, runner and add-on configuration, and agent session management. WarpBuild is backed by Y Combinator.
image: https://www.warpbuild.com/og-images/og-common.png
layout: provider
modified: '2026-12-24'
name: WarpBuild
nav: Providers
network: true
overview: 'WarpBuild publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including v1 Runner Images API, v1 Runners API, v1 Stacks API, and 1 more. Tagged areas include Company, CI/CD, GitHub Actions, Build Runners, and Developer Tools.


  The WarpBuild catalog on APIs.io includes 1 Spectral governance ruleset.


  WarpBuild''s developer surface includes CLI, changelog, authentication, sandbox, documentation, API reference, getting-started guide, and 34 more developer resources.'
plans:
- name: WarpBuild Plans Pricing
  plan_count: 6
  slug: warpbuild-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: WarpBuild Rate Limits
  slug: warpbuild-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: WarpBuild API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: warpbuild-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.79
  coverage:
    artifact_dirs: 28
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 54.2
    developer_ergonomics: 66.9
    discoverability: 66.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WarpBuild Authentication
  slug: warpbuild-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: WarpBuild Domain Security
  slug: warpbuild-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: WarpBuild Trust Center
  slug: warpbuild-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: audit-runner-inventory
  slug: warpbuild-audit-runner-inventory
  url: https://artifacts.apis.io/warpbuild/skills/warpbuild-audit-runner-inventory.md
- name: create-image-and-runner
  slug: warpbuild-create-image-and-runner
  url: https://artifacts.apis.io/warpbuild/skills/warpbuild-create-image-and-runner.md
- name: manage-runner-lifecycle
  slug: warpbuild-manage-runner-lifecycle
  url: https://artifacts.apis.io/warpbuild/skills/warpbuild-manage-runner-lifecycle.md
slug: warpbuild
tags:
- Company
- CI/CD
- GitHub Actions
- Build Runners
- Developer Tools
- DevOps
- Docker
- Cloud Infrastructure
- Caching
website: https://www.warpbuild.com
---
