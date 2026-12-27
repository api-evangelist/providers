---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Remote, anonymous Model Context Protocol server (streamable HTTP) hosted by OSS Nokalva on asn1.io. Its tools validate ASN.1 schemas, compile them into Python or Rust codecs, encode ASN.1 values to he
  name: ASN.1 Compiler MCP Server
  slug: asn1-compiler-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/asn1-io/plans/asn1-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asn1-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/asn1-io/changelog/asn1-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/asn1-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/asn1-io/conventions/asn1-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asn1-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/asn1-io/authentication/asn1-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asn1-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/asn1-io/mcp/asn1-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/asn1-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/asn1-io/hosts/asn1-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/asn1-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/asn1-io/vendors/asn1-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/asn1-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/asn1-io/packages/asn1-io-packages.yml
  title: ''
  type: SDKs
  url: packages/asn1-io-packages.yml
- group: build
  href: https://artifacts.apis.io/asn1-io/packages/asn1-io-packages.yml
  title: ''
  type: Packages
  url: packages/asn1-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/asn1-io/security/asn1-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asn1-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asn1.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asn1.io/asn1io-privacy-policy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://asn1.io/Products/Scenarios.aspx
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OSSNokalva
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/OSSNokalva/asn1.io_mcp
- group: other
  title: ''
  type: ParentCompany
  url: https://www.oss.com
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://asn1.io/asn1io-privacy-policy.html
created: '2026-12-24'
description: ASN.1 IO (asn1.io) is the web tools site of OSS Nokalva, Inc., the Somerset, New Jersey ASN.1 tools vendor. It hosts browser tools for compiling, encoding, decoding and validating ASN.1 schemas and data (ASN.1 Playground, ASN.1/Python, ASN.1/Rust and ASN.1/C compilers, schema analyzer, PKI/DER and telecom CDR inspectors, NAS message decoder, json2asn and proto2asn converters, asn1doc), a VS Code extension, and a public remote Model Context Protocol server at https://asn1.io/mcp that lets AI agents validate and compile ASN.1 schemas, encode and decode ASN.1 data across BER, DER, PER, UPER, OER, JER and XER, and convert JSON or JSON Schema into ASN.1.
layout: provider
mcp_servers:
- description: Remote MCP server at asn1.io over streamable HTTP; 5 tools listed.
  name: ASN.1 Compiler MCP Server
  slug: asn1compiler-mcpwrapper
modified: '2026-12-24'
name: ASN.1 IO
nav: Providers
network: true
overview: 'ASN.1 IO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ASN.1, Encoding, Schema Compiler, Telecommunications, and MCP.


  ASN.1 IO''s developer surface includes changelog, authentication, pricing, documentation, and 13 more developer resources.'
plans:
- name: ASN.1 IO Plans Pricing
  plan_count: 20
  slug: asn1-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: ASN.1 IO Rate Limits
  slug: asn1-io-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 20.4
      score: 12.1
      weight: 0.15
    base: 23.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 65.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ASN.1 IO Authentication
  slug: asn1-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ASN.1 IO Domain Security
  slug: asn1-io-domain-security
  summary_line: TLSv1.2
slug: asn1-io
tags:
- ASN.1
- Encoding
- Schema Compiler
- Telecommunications
- MCP
- Developer Tools
- PKI
- Code Generation
website: https://asn1.io/
---
