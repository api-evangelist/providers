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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: A single read-only GET endpoint, /api/v1/metrics on api.cloudcostwise.io, that serves cost-waste signals (estimated monthly savings and waste item counts by waste type, resource type, confidence and r
  name: CloudWise Prometheus Metrics API
  slug: prometheus-metrics-api
- description: The open-source (Apache-2.0) cloudcostwise command line tool and stdio MCP server, installed from PyPI and run with uvx or pipx, that scans the user's own AWS account for waste with local read-only cr
  name: cloudcostwise CLI and MCP Server
  slug: cloudcostwise-mcp-server
- baseURL: https://api.cloudcostwise.io
  baseurl_source: declared
  description: 'Endpoints the CloudWise documentation names for programmatic access to the hosted product: Report Builder generation, preview, field listing and template management under /api/v1/reports, and deletion'
  name: CloudWise Application API
  slug: cloudcostwise-io-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/cloudcostwise-io/rate-limits/cloudcostwise-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudcostwise-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudcostwise-io/plans/cloudcostwise-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudcostwise-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudcostwise-io/rules/cloudcostwise-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudcostwise-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudcostwise-io/vocabulary/cloudcostwise-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudcostwise-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudcostwise-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/cloudcostwise-io/cli/cloudcostwise-io-cli.yml
  title: ''
  type: CLI
  url: cli/cloudcostwise-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/cloudcostwise-io/changelog/cloudcostwise-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudcostwise-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudcostwise-io/conventions/cloudcostwise-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudcostwise-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/cloudcostwise-io/sandbox/cloudcostwise-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cloudcostwise-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cloudcostwise-io/security/cloudcostwise-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudcostwise-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudcostwise-io/authentication/cloudcostwise-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudcostwise-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudcostwise-io/lifecycle/cloudcostwise-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudcostwise-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudcostwise-io/errors/cloudcostwise-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudcostwise-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudcostwise-io/conformance/cloudcostwise-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudcostwise-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudcostwise-io/llms/cloudcostwise-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudcostwise-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cloudcostwise-io/mcp/cloudcostwise-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cloudcostwise-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudcostwise-io/mcp/cloudcostwise-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudcostwise-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/cloudcostwise-io/hosts/cloudcostwise-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cloudcostwise-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudcostwise-io/integrations/cloudcostwise-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cloudcostwise-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudcostwise-io/vendors/cloudcostwise-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cloudcostwise-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloudcostwise-io/packages/cloudcostwise-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudcostwise-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudcostwise-io/packages/cloudcostwise-io-packages.yml
  title: ''
  type: Packages
  url: packages/cloudcostwise-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cloudcostwise-io/security/cloudcostwise-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudcostwise-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudcostwise.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudcostwise.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudcostwise.io/guide/quick-start
- group: company
  title: ''
  type: Blog
  url: https://cloudcostwise.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://cloudcostwise.io/blog/feed.xml
- group: company
  title: ''
  type: Newsroom
  url: https://cloudcostwise.io/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudwise-app
- group: start
  title: ''
  type: Login
  url: https://cloudcostwise.io/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudcostwise.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudcostwise.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudcostwise.io/terms
- group: auth
  title: ''
  type: Security
  url: https://cloudcostwise.io/security
- group: operate
  title: ''
  type: Support
  url: https://cloudcostwise.io/contact
- group: company
  title: ''
  type: About
  url: https://cloudcostwise.io/about
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloudcostwise.io/whats-new
- group: build
  title: ''
  type: CLI
  url: https://cloudcostwise.io/cli
- group: other
  title: ''
  type: DataResidency
  url: https://cloudcostwise.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cloudcostwise.io/privacy
created: '2026-12-24'
description: 'CloudWise finds AWS waste: idle, unattached, oversized and forgotten resources across EC2, EBS, S3, RDS, Lambda and dozens of other AWS services, with a validation level published for every waste check. Its free, open-source (Apache-2.0) cloudcostwise CLI and local MCP server (PyPI package cloudcostwise) scan an account on the user''s own machine with read-only credentials and send nothing to CloudWise unless the user opts in. The hosted product adds scheduled scans of connected accounts, anomaly alerts, approved remediation with rollback on the Agentic plan, Air-Gapped uploads on the Compliance plan, and a Prometheus /metrics endpoint authenticated with cw_ API keys. AWS consultancies and MSPs can run a white-label partner build under a Partner licence. CloudWise is operated by 15331269 CANADA INC., a Canadian corporation, and states there is no general public API beyond the metrics endpoint.'
image: https://raw.githubusercontent.com/cloudwise-app/cloudcostwise/HEAD/.claude-plugin/icon.png
layout: provider
mcp_servers:
- description: MCP server; 4 tools listed.
  name: CloudWise MCP Server
  slug: io-github-cloudwise-app-cloudcostwise
modified: '2026-12-24'
name: CloudWise
nav: Providers
network: true
overview: 'CloudWise is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Application API, and 2 more. Tagged areas include Company, Amazon Web Services, Cloud Cost Optimization, FinOps, and MCP.


  The CloudWise catalog on APIs.io includes 1 Spectral governance ruleset.


  CloudWise''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, and 34 more developer resources.'
plans:
- name: CloudWise Plans Pricing
  plan_count: 4
  slug: cloudcostwise-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: CloudWise Rate Limits
  slug: cloudcostwise-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: CloudWise API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: cloudcostwise-io-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    base: 46.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.06
  coverage:
    artifact_dirs: 24
    catalog_earned: 64.8
    catalog_earned_first_party: 24.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 69.8
    discoverability: 70.0
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CloudWise Authentication
  slug: cloudcostwise-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CloudWise Domain Security
  slug: cloudcostwise-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CloudWise Vulnerability Disclosure
  slug: cloudcostwise-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: aws-waste-scan
  slug: cloudcostwise-io-aws-waste-scan
  url: https://artifacts.apis.io/cloudcostwise-io/skills/cloudcostwise-io-aws-waste-scan.md
slug: cloudcostwise-io
tags:
- Company
- Amazon Web Services
- Cloud Cost Optimization
- FinOps
- MCP
- CLI
- Prometheus
- Open Source
website: https://cloudcostwise.io/
---
