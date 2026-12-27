---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The GraphQL API served by the Quilt registry of each self-hosted Quilt stack at <registry-url>/graphql. It backs the Quilt catalog and the quilt3.admin Python API: buckets, packages and revisions, sea'
  name: Quilt Platform GraphQL API
  slug: quilt-platform-graphql-api
- description: A remote Model Context Protocol server that each Quilt stack serves behind Quilt Connect Server at https://<connect-host>/mcp/platform/mcp, authenticated with OAuth 2.1 (PKCE, dynamic client registrat
  name: Quilt Platform MCP Server
  slug: quilt-platform-mcp-server
- description: The open-source quilt3 Python SDK and command line interface for creating, browsing, pushing and installing Quilt data packages in Amazon S3, authenticating to a Quilt catalog interactively or with AP
  name: Quilt Python SDK (quilt3)
  slug: quilt3-python-sdk
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/quilt-data/rate-limits/quilt-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quilt-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quilt-data/plans/quilt-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quilt-data-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/quilt-data/cli/quilt-data-cli.yml
  title: ''
  type: CLI
  url: cli/quilt-data-cli.yml
- group: operate
  href: https://artifacts.apis.io/quilt-data/changelog/quilt-data-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quilt-data-changelog.yml
- group: design
  href: https://artifacts.apis.io/quilt-data/conventions/quilt-data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quilt-data-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.quilt.bio/security
- group: auth
  href: https://artifacts.apis.io/quilt-data/authentication/quilt-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quilt-data-authentication.yml
- group: design
  href: https://artifacts.apis.io/quilt-data/lifecycle/quilt-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quilt-data-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quilt-data/errors/quilt-data-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/quilt-data-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/quilt-data/llms/quilt-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quilt-data-llms.txt
- group: build
  href: https://artifacts.apis.io/quilt-data/mcp/quilt-data-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/quilt-data-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/quilt-data/mcp/quilt-data-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quilt-data-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quilt-data/well-known/quilt-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quilt-data-well-known.yml
- group: other
  href: https://artifacts.apis.io/quilt-data/hosts/quilt-data-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quilt-data-hosts.yml
- group: build
  href: https://artifacts.apis.io/quilt-data/integrations/quilt-data-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quilt-data-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quilt-data/vendors/quilt-data-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quilt-data-vendors.yml
- group: build
  href: https://artifacts.apis.io/quilt-data/packages/quilt-data-packages.yml
  title: ''
  type: SDKs
  url: packages/quilt-data-packages.yml
- group: build
  href: https://artifacts.apis.io/quilt-data/packages/quilt-data-packages.yml
  title: ''
  type: Packages
  url: packages/quilt-data-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.quilt.bio/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.quilt.bio/
- group: company
  title: ''
  type: Website
  url: https://www.quilt.bio/
- group: auth
  href: https://artifacts.apis.io/quilt-data/security/quilt-data-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quilt-data-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quilt-data/security/quilt-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quilt-data-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quilt.bio/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.quilt.bio/quilt-python-sdk/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.quilt.bio/quilt-python-sdk/quickstart
- group: company
  title: ''
  type: Blog
  url: https://blog.quilt.bio/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quiltdata
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quilt.bio/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quilt.bio/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quilt.bio/privacy-policy
- group: operate
  title: Quilt Knowledge Base
  type: HelpCenter
  url: https://kb.quilt.bio/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.quilt.bio/quilt-python-sdk/more/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.quilt.bio/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.quilt.bio/security
created: '2026-12-23'
description: Quilt Data, Inc. (Quilt) builds a scientific data management platform on AWS that turns data in Amazon S3 into versioned, metadata-rich data packages for life-sciences, biotech and pharma teams. The platform deploys inside the customer's own AWS account (CloudFormation or Terraform, sold through AWS Marketplace) and exposes a catalog web UI, a GraphQL registry API, the open-source quilt3 Python SDK and CLI, and a remote Platform MCP Server behind Quilt Connect Server so AI assistants can search, read and create packages under the user's Quilt role.
image: https://www.quilt.bio/hubfs/quilt_with_wwwurl.png
layout: provider
mcp_servers:
- description: Remote MCP server at {connect-host} over streamable HTTP requiring OAuth; 4 tools listed.
  name: Quilt Platform MCP Server
  slug: quilt-platform-mcp-server
modified: '2026-12-23'
name: Quilt Data
nav: Providers
network: true
overview: 'Quilt Data is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Management, Data Packages, Life Sciences, and Amazon S3.


  Quilt Data''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 28 more developer resources.'
plans:
- name: Quilt Data Plans Pricing
  plan_count: 4
  slug: quilt-data-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Quilt Data Rate Limits
  slug: quilt-data-rate-limits
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 12.1
      score: 26.4
      weight: 0.15
    base: 51.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 72.1
    discoverability: 73.3
    operational_transparency: 57.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Quilt Data Authentication
  slug: quilt-data-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Quilt Data Domain Security
  slug: quilt-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Quilt Data Trust Center
  slug: quilt-data-trust-center
  summary_line: SOC 2, HIPAA, GxP, 21 CFR Part 11
slug: quilt-data
tags:
- Company
- Data Management
- Data Packages
- Life Sciences
- Amazon S3
- Data Versioning
- GraphQL
- MCP
- Python SDK
- Bioinformatics
website: https://www.quilt.bio/
---
