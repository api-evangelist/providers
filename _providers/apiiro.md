---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_registry_listing: hosted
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Apiiro product API documented behind authentication.
  name: Apiiro API
  slug: apiiro-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/apiiro/mcp/apiiro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apiiro-mcp.yml
- group: other
  href: https://artifacts.apis.io/apiiro/hosts/apiiro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiiro-hosts.yml
- group: other
  href: https://artifacts.apis.io/apiiro/vendors/apiiro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiiro-vendors.yml
- group: build
  href: https://artifacts.apis.io/apiiro/packages/apiiro-packages.yml
  title: ''
  type: SDKs
  url: packages/apiiro-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.apiiro.com
- group: auth
  href: https://artifacts.apis.io/apiiro/security/apiiro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apiiro-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apiiro/security/apiiro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiiro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apiiro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apiiro.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apiiro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apiiro.com/
- group: company
  title: ''
  type: Blog
  url: https://www.apiiro.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.apiiro.com/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apiiro
- group: build
  href: https://artifacts.apis.io/apiiro/packages/apiiro-packages.yml
  title: ''
  type: Packages
  url: packages/apiiro-packages.yml
- group: build
  href: https://artifacts.apis.io/apiiro/cli/apiiro-cli.yml
  title: ''
  type: CLI
  url: cli/apiiro-cli.yml
- group: start
  title: ''
  type: Login
  url: https://app.apiiro.com/
- group: start
  title: ''
  type: Signup
  url: https://www.apiiro.com/thank-you-demo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apiiro.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apiiro.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apiiro.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.apiiro.com/platform/data-fabric/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apiiro.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.apiiro.com/
- group: auth
  href: https://artifacts.apis.io/apiiro/well-known/apiiro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apiiro-security.txt
- group: agent
  href: https://artifacts.apis.io/apiiro/well-known/apiiro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiiro-well-known.yml
- group: agent
  href: https://artifacts.apis.io/apiiro/llms/apiiro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiiro-llms.txt
- group: design
  href: https://artifacts.apis.io/apiiro/lifecycle/apiiro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apiiro-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/apiiro/security/apiiro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apiiro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apiiro/security/apiiro-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/apiiro-vulnerability-disclosure.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apiiro/mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apiiro/marketplace
coverage:
  checked: '2026-10-05'
  detail: Documentation redirects to login at identity.apiiro.com requiring authentication.
  evidence:
  - status: 307
    url: https://docs.apiiro.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Apiiro is an Application Security Posture Management (ASPM) company that helps organizations secure modern and AI-assisted ("agentic") software development. Its AppSec Data Fabric ingests code, cloud, runtime, and pipeline signals to build a Risk Graph and Software Graph, and its Guardian Agent applies AI to triage and remediate risk across AI SAST, AI SCA, AI SPM, AI threat modeling, API security, secrets security, software supply chain security (SSCS), and autofix/prevention workflows. Apiiro is a cybersecurity portfolio company of Greylock. The product API and developer documentation are gated behind an Apiiro identity provider (identity.apiiro.com); this network profile is built from Apiiro's public marketing, security.txt, status, and trust surfaces.
image: https://www.apiiro.com/
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.apiiro.com over HTTP.
  name: Apiiro MCP Server
  slug: apiiro
modified: '2026-07-17'
name: Apiiro
nav: Providers
network: true
overview: 'Apiiro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Application Security, ASPM, and DevSecOps.


  Apiiro''s developer surface includes support, documentation, API reference, engineering blog, getting-started guide, CLI, signup flow, and 25 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 21.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.72
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 66.7
    operational_transparency: 33.3
  previous_composite: 21.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apiiro/apiiro-2026-07-25T200624.png
security:
- kind: domain-security
  name: Apiiro Domain Security
  slug: apiiro-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Apiiro Vulnerability Disclosure
  slug: apiiro-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Apiiro Trust Center
  slug: apiiro-trust-center
  summary_line: SOC 2, ISO 27001
slug: apiiro
tags:
- Company
- Cybersecurity
- Application Security
- ASPM
- DevSecOps
- Software Supply Chain Security
- AI Security
- Code Security
website: https://www.apiiro.com/
---
