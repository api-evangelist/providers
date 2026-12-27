---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Free, read-only remote Model Context Protocol server (Streamable HTTP, no authentication) that lets an AI assistant query custody platform scores, the custody incident registry, the hardware wallet ru
  name: Proof of Custody MCP Server
  slug: proof-of-custody-mcp-server
- description: 'Machine-readable CC BY 4.0 datasets served as static JSON and CSV: platform scores with all six category scores, the custody failure registry, the hardware wallet rubric, custody models, ETF custody c'
  name: Proof of Custody Datasets
  slug: proof-of-custody-datasets
- description: 'JSON endpoint publishing the custody fit engine rules: which custody models fit a described situation by published rules (a recovery floor and an exposure ceiling), with model status, reasons, flags a'
  name: Proof of Custody Custody Fit API
  slug: custody-fit-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/proofofcustody-io/plans/proofofcustody-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proofofcustody-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/proofofcustody-io/changelog/proofofcustody-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proofofcustody-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/proofofcustody-io/conventions/proofofcustody-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proofofcustody-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/proofofcustody-io/authentication/proofofcustody-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proofofcustody-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/proofofcustody-io/lifecycle/proofofcustody-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proofofcustody-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/proofofcustody-io/llms/proofofcustody-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proofofcustody-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/proofofcustody-io/mcp/proofofcustody-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proofofcustody-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/proofofcustody-io/hosts/proofofcustody-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proofofcustody-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/proofofcustody-io/integrations/proofofcustody-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proofofcustody-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/proofofcustody-io/vendors/proofofcustody-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proofofcustody-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://proofofcustody.io/learn/is-your-custody-setup-safe
- group: company
  title: ''
  type: Website
  url: https://proofofcustody.io/
- group: auth
  href: https://artifacts.apis.io/proofofcustody-io/security/proofofcustody-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proofofcustody-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://proofofcustody.io/ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://proofofcustody.io/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://proofofcustody.io/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proofofcustody.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proofofcustody.io/terms
- group: build
  title: ''
  type: GitHubIssues
  url: https://github.com/onrampbtc/bitcoin-custody-dataset/issues
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/onrampbtc/bitcoin-custody-dataset
- group: company
  title: ''
  type: About
  url: https://proofofcustody.io/about
created: '2026-12-25'
description: Proof of Custody (proofofcustody.io) is an independent comparison and scoring publication for bitcoin custody, published by Onramp Bitcoin. It scores exchanges, qualified custodians, ETFs, IRAs, collaborative multisig and multi-institution custody on a published six-category weighted methodology, maintains a dated registry of custody failures and a hardware wallet rubric, and exposes that data to AI agents through a free, anonymous, read-only remote MCP server and CC BY 4.0 JSON/CSV datasets.
image: https://proofofcustody.io/og-image.png
json_schemas:
- name: Proof of Custody platform score record
  property_count: 15
  slug: proofofcustody-io-platform-scores
layout: provider
mcp_servers:
- description: Remote MCP server at proofofcustody.io over streamable HTTP; 17 tools listed.
  name: Proof of Custody MCP server
  slug: proof-of-custody
modified: '2026-12-25'
name: Proof of Custody
nav: Providers
network: true
overview: 'Proof of Custody is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Custody, Cryptocurrency, Datasets, and MCP.


  Proof of Custody''s developer surface includes changelog, authentication, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Proof of Custody Plans Pricing
  plan_count: 1
  slug: proofofcustody-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Proof of Custody Rate Limits
  slug: proofofcustody-io-rate-limits
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 13.3
      score: 15.2
      weight: 0.15
    base: 26.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.4
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.4
    catalog_earned_first_party: 8.0
    catalog_gap: 61.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 32.6
    discoverability: 81.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Proof of Custody Authentication
  slug: proofofcustody-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Proof of Custody Domain Security
  slug: proofofcustody-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: proofofcustody-io
tags:
- Bitcoin
- Custody
- Cryptocurrency
- Datasets
- MCP
- Ratings
- Research
- Open Data
website: https://proofofcustody.io/
---
