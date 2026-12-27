---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Versioned REST API exposed by the Deep Instinct DSX management console (D-Appliance) at https://<your-tenant-fqdn>/api/v1. Covers devices, device groups, policies, events (including the JSON event-sea
  name: Deep Instinct DSX Management REST API
  slug: deep-instinct-dsx-management-rest-api
- description: Model Context Protocol server hosted on Deep Instinct's customer portal at https://portal.deepinstinct.com/mcp, advertised through RFC 9728 protected-resource metadata and an RFC 8414 authorization-se
  name: Deep Instinct Portal MCP Server
  slug: deep-instinct-portal-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.deepinstinct.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.deepinstinct.com/
- group: operate
  title: ''
  type: Support
  url: https://www.deepinstinct.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.deepinstinct.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.deepinstinct.com/blog/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepinstinct
- group: start
  title: ''
  type: SignUp
  url: https://www.deepinstinct.com/request-a-demo
- group: start
  title: ''
  type: Login
  url: https://portal.deepinstinct.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deepinstinct.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deepinstinct.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.deepinstinct.com/compliance-certification-evaluation
- group: agent
  href: https://artifacts.apis.io/deep-instinct/mcp/deep-instinct-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deep-instinct-mcp.yml
- group: auth
  href: https://artifacts.apis.io/deep-instinct/scopes/deep-instinct-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/deep-instinct-scopes.yml
- group: auth
  href: https://artifacts.apis.io/deep-instinct/authentication/deep-instinct-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deep-instinct-authentication.yml
- group: agent
  href: https://artifacts.apis.io/deep-instinct/well-known/deep-instinct-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deep-instinct-well-known.yml
- group: design
  href: https://artifacts.apis.io/deep-instinct/conventions/deep-instinct-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deep-instinct-conventions.yml
- group: design
  href: https://artifacts.apis.io/deep-instinct/conformance/deep-instinct-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deep-instinct-conformance.yml
- group: design
  href: https://artifacts.apis.io/deep-instinct/lifecycle/deep-instinct-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deep-instinct-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/deep-instinct/security/deep-instinct-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deep-instinct-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/deep-instinct/security/deep-instinct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deep-instinct-domain-security.yml
- group: build
  href: https://artifacts.apis.io/deep-instinct/packages/deep-instinct-packages.yml
  title: ''
  type: Packages
  url: packages/deep-instinct-packages.yml
- group: design
  href: https://artifacts.apis.io/deep-instinct/errors/deep-instinct-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deep-instinct-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/deep-instinct/llms/deep-instinct-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deep-instinct-llms.txt
- group: commercial
  href: https://artifacts.apis.io/deep-instinct/terms/deep-instinct-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deep-instinct-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deep-instinct/privacy/deep-instinct-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deep-instinct-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deep-instinct/compliance/deep-instinct-compliance.yml
  title: ''
  type: Attestations
  url: compliance/deep-instinct-compliance.yml
- group: other
  href: https://artifacts.apis.io/deep-instinct/eligibility/deep-instinct-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deep-instinct-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/deep-instinct/data-license/deep-instinct-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deep-instinct-data-license.yml
created: '2026-08-01'
description: Deep Instinct is a preemptive data security company that applies a purpose-built deep learning framework (the DSX Brain) to prevent and explain unknown malware, ransomware and zero-day threats in real time, without signatures, heuristics, cloud lookups or external threat feeds. Its DSX platform protects data across cloud storage, network-attached storage (Dell CAVA, NetApp Vscan), applications and endpoints, and pairs the prevention engine with DSX Companion (DIANNA), a GenAI analysis assistant that produces human-readable explanations of novel attacks for SOC triage. The DSX management console (D-Appliance) exposes a versioned REST API at /api/v1 for device, group, policy, event, hash allow/block-list, remote remediation and audit-log automation, and Deep Instinct's customer portal now also fronts an OAuth-protected MCP server for agent access to portal content.
image: https://www.deepinstinct.com/image/bltefff210f63a383a8/68937a472607b85c9942030a/Meta_Home_1200_x_627.png
layout: provider
mcp_servers:
- description: Remote MCP server at portal.deepinstinct.com over HTTP.
  name: Deep Instinct MCP Server
  slug: deep-instinct-portal
modified: '2026-08-01'
name: Deep Instinct
nav: Providers
network: true
overview: 'Deep Instinct is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Endpoint Security, Malware Prevention, Ransomware, and Deep Learning.


  Deep Instinct''s developer surface includes support, engineering blog, signup flow, authentication, and 24 more developer resources.'
random_paper: 15
scopes:
- name: Deep Instinct Scopes
  scope_count: 2
  slug: deep-instinct-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 27.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 30.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deep-instinct/deep-instinct-2026-08-07T164228.png
security:
- kind: authentication
  name: Deep Instinct Authentication
  slug: deep-instinct-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Deep Instinct Domain Security
  slug: deep-instinct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Deep Instinct Trust Center
  slug: deep-instinct-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018:2019, PCI DSS, GDPR
slug: deep-instinct
tags:
- Cybersecurity
- Endpoint Security
- Malware Prevention
- Ransomware
- Deep Learning
- Threat Prevention
- Data Security
- Endpoint Detection and Response
- SOC Automation
- MCP
website: https://www.deepinstinct.com/
---
