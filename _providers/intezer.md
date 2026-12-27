---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    auth_clarity: bearer
    cli: quarter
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Intezer Platform API 2.0 — submit files, URLs, hashes and endpoint scans for autonomous malware analysis and code-reuse detection, poll analysis status, and retrieve verdicts, sub-analyses and IOCs. A
  name: Intezer Platform API
  slug: intezer-platform-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/intezer/plans/intezer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intezer-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://intezer.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://analyze.intezer.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.intezer.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.intezer.com/docs
- group: company
  title: ''
  type: Blog
  url: https://intezer.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://intezer.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://analyze.intezer.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intezer.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intezer.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intezer
- group: build
  href: https://artifacts.apis.io/intezer/packages/intezer-packages.yml
  title: ''
  type: Packages
  url: packages/intezer-packages.yml
- group: build
  href: https://artifacts.apis.io/intezer/packages/intezer-packages.yml
  title: ''
  type: SDKs
  url: packages/intezer-packages.yml
- group: build
  href: https://artifacts.apis.io/intezer/cli/intezer-cli.yml
  title: ''
  type: CLI
  url: cli/intezer-cli.yml
- group: agent
  href: https://artifacts.apis.io/intezer/mcp/intezer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intezer-mcp.yml
- group: auth
  href: https://artifacts.apis.io/intezer/authentication/intezer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intezer-authentication.yml
- group: design
  href: https://artifacts.apis.io/intezer/conventions/intezer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intezer-conventions.yml
- group: design
  href: https://artifacts.apis.io/intezer/lifecycle/intezer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/intezer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/intezer/conformance/intezer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intezer-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://intezer.com/security/
- group: auth
  href: https://artifacts.apis.io/intezer/security/intezer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intezer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intezer/security/intezer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intezer-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/intezer/terms/intezer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intezer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intezer/privacy/intezer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intezer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intezer/compliance/intezer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/intezer-compliance.yml
- group: other
  href: https://artifacts.apis.io/intezer/eligibility/intezer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intezer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/intezer/data-license/intezer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intezer-data-license.yml
created: '2026-07-17'
description: Intezer operates a Forensic AI SOC platform that autonomously triages, investigates and helps respond to every security alert flowing from an organization's EDR, NDR, SIEM, identity, cloud and email-security tooling. Its investigation engine combines Genetic Malware Analysis (code-reuse mapping against a large genome of trusted and malicious software), dynamic and static analysis, memory forensics, sandboxing and agentic AI reasoning to reach a verdict on alerts in under two minutes. The Intezer Platform API 2.0 exposes this analysis surface programmatically — submitting files, URLs, hashes and endpoint scans for analysis, retrieving verdicts and code-reuse results, and querying IOCs — and is offered alongside an official Python SDK, a CLI, and an MCP server that connects AI agents such as Claude, Cursor and Codex to case histories and investigation context.
image: https://intezer.com/wp-content/uploads/2023/05/intezer-logo.svg
layout: provider
mcp_servers:
- description: Official Intezer MCP server for security operations. Sits as a layer between an organization's detection systems (EDR, NDR, SIEM, identity, cloud, email security) and AI agents, giving agents access t
  name: Intezer MCP Server
  slug: intezer
modified: '2026-07-19'
name: Intezer
nav: Providers
network: true
overview: 'Intezer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, Malware Analysis, and Threat Intelligence.


  Intezer''s developer surface includes documentation, API reference, engineering blog, pricing, CLI, authentication, and 21 more developer resources.'
plans:
- name: Intezer Plans Pricing
  plan_count: 2
  slug: intezer-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 35.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 37.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intezer/intezer-2026-07-25T222717.png
security:
- kind: authentication
  name: Intezer Authentication
  slug: intezer-authentication
  summary_line: apiKey/http-bearer · 2 schemes
- kind: domain-security
  name: Intezer Domain Security
  slug: intezer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Intezer Trust Center
  slug: intezer-trust-center
  summary_line: SOC 2 Type II
slug: intezer
tags:
- Company
- Cybersecurity
- Security
- Malware Analysis
- Threat Intelligence
- SOC
- Incident Response
- Artificial Intelligence
- Automation
website: https://intezer.com
---
