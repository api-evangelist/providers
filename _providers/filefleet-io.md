---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    mcp_registry_listing: hosted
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
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, no authentication) with read-only tools to find a form's upload requirements, check a file's details against them, and build a filefleet.io requirement link that fi
  name: FileFleet MCP Server
  slug: filefleet-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/filefleet-io/plans/filefleet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filefleet-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/filefleet-io/changelog/filefleet-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/filefleet-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/filefleet-io/conventions/filefleet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filefleet-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/filefleet-io/authentication/filefleet-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filefleet-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/filefleet-io/conformance/filefleet-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filefleet-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filefleet-io/mcp/filefleet-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filefleet-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/filefleet-io/hosts/filefleet-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/filefleet-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/filefleet-io/integrations/filefleet-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/filefleet-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/filefleet-io/packages/filefleet-io-packages.yml
  title: ''
  type: SDKs
  url: packages/filefleet-io-packages.yml
- group: build
  href: https://artifacts.apis.io/filefleet-io/packages/filefleet-io-packages.yml
  title: ''
  type: Packages
  url: packages/filefleet-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://filefleet.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FileFleet
- group: auth
  href: https://artifacts.apis.io/filefleet-io/security/filefleet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filefleet-io-domain-security.yml
created: '2026-12-25'
description: FileFleet (filefleet.io, a trademark of Circular Motion Capital Management LLC) offers free browser-based PDF, image and QR tools that run on the user's device, plus a hosted Model Context Protocol server that tells AI assistants what upload forms accept (passport, visa and exam photos), checks file details against those rules, and makes links that fix files to fit. A paid file-fixing API for businesses and AI agents, Make it pass, is waitlist-only.
image: https://github.com/FileFleet.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.filefleet.io over streamable HTTP; 3 tools listed.
  name: FileFleet MCP server
  slug: io-filefleet-filefleet
modified: '2026-12-25'
name: FileFleet
nav: Providers
network: true
overview: 'FileFleet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, File Conversion, PDF, and Image Processing.


  FileFleet''s developer surface includes changelog, authentication, and 11 more developer resources.'
plans:
- name: FileFleet Plans Pricing
  plan_count: 2
  slug: filefleet-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: FileFleet Rate Limits
  slug: filefleet-io-rate-limits
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.82
      facet: regulatory
      mean: 17.9
      score: 12.4
      weight: 0.15
    base: 18.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FileFleet Authentication
  slug: filefleet-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FileFleet Domain Security
  slug: filefleet-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: filefleet-io
tags:
- Company
- MCP
- File Conversion
- PDF
- Image Processing
- AI Assistant
- Document Requirements
website: https://filefleet.io/
---
