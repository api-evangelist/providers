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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Xen Orchestra REST API is the modern, public, REST-like API for automating XCP-ng infrastructure managed by Xen Orchestra. It is versioned (all URLs start with /rest/v0), served by each customer's
  name: Xen Orchestra REST API
  slug: xen-orchestra-rest-api
- description: Official local (stdio) MCP server for Xen Orchestra, published on npm as @xen-orchestra/mcp, that lets AI assistants query and, when enabled, manage XO infrastructure through the REST API of a self-ho
  name: Xen Orchestra MCP Server
  slug: xen-orchestra-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/vates/plans/vates-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vates-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/vates/cli/vates-cli.yml
  title: ''
  type: CLI
  url: cli/vates-cli.yml
- group: design
  href: https://artifacts.apis.io/vates/conventions/vates-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vates-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vates/security/vates-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vates-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vates/security/vates-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vates-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vates/authentication/vates-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vates-authentication.yml
- group: design
  href: https://artifacts.apis.io/vates/lifecycle/vates-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vates-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/vates/llms/vates-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vates-llms.txt
- group: agent
  href: https://artifacts.apis.io/vates/mcp/vates-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vates-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vates/well-known/vates-git-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vates-git-security.txt
- group: agent
  href: https://artifacts.apis.io/vates/well-known/vates-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vates-well-known.yml
- group: other
  href: https://artifacts.apis.io/vates/hosts/vates-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vates-hosts.yml
- group: build
  href: https://artifacts.apis.io/vates/packages/vates-packages.yml
  title: ''
  type: SDKs
  url: packages/vates-packages.yml
- group: build
  href: https://artifacts.apis.io/vates/packages/vates-packages.yml
  title: ''
  type: Packages
  url: packages/vates-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vates.tech/en/news
- group: auth
  href: https://artifacts.apis.io/vates/security/vates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vates-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vates.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vates.tech/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vates.tech/category/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vatesfr
- group: start
  title: ''
  type: Login
  url: https://account.vates.tech/
- group: company
  title: ''
  type: Blog
  url: https://vates.tech/de/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.vates.tech/pricing-licencing/pricing-addons
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vates.tech/en/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vates.tech/en/legal/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://help.vates.tech/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vates.tech/status/default
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xen-orchestra.com/automation/restapi
created: '2026-11-24'
description: 'Vates is the French company behind the Vates Virtualization Management Stack (Vates VMS): the open source XCP-ng hypervisor and the Xen Orchestra management and backup platform, sold as supported bundles with add-ons such as XOSTOR and XO Proxy. Xen Orchestra exposes a versioned REST API (/rest/v0) on each self-hosted appliance, alongside its historical JSON-RPC API, plus a first-party MCP server (@xen-orchestra/mcp), xo-cli, a Go SDK, Terraform/OpenTofu, Pulumi and Packer providers and Kubernetes integrations.'
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 32 tools listed.
  name: Xen Orchestra MCP Server
  slug: xen-orchestra-mcp-server
modified: '2026-11-24'
name: Vates
nav: Providers
network: true
overview: 'Vates is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtualization, Hypervisor, Infrastructure, and Backup.


  Vates'' developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 21 more developer resources.'
plans:
- name: Vates Plans Pricing
  plan_count: 7
  slug: vates-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Vates Rate Limits
  slug: vates-rate-limits
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 36.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 80.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vates Authentication
  slug: vates-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Vates Domain Security
  slug: vates-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vates Vulnerability Disclosure
  slug: vates-vulnerability-disclosure
  summary_line: no policy recorded
slug: vates
tags:
- Company
- Virtualization
- Hypervisor
- Infrastructure
- Backup
- Open Source
- DevOps
- MCP
website: https://vates.tech/
---
