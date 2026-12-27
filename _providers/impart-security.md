---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: na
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
    mcp_server: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Impart Security's v0 REST management API — programmatically manage specs, API/log bindings, connectors, core rules, rule scripts and recipes, lists, labels, tags, event monitors, and notification temp
  name: Impart Security v0 REST API
  slug: impart-security-v0-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.impart.ai/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.impart.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.impartsecurity.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.impartsecurity.net/
- group: company
  title: ''
  type: Blog
  url: https://www.impart.ai/resource-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/impart-security
- group: start
  title: ''
  type: SignUp
  url: https://www.impart.ai/demo
- group: operate
  title: ''
  type: Support
  url: mailto:support@impart.security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.impart.ai/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.impart.ai/
- group: build
  href: https://artifacts.apis.io/impart-security/packages/impart-security-packages.yml
  title: ''
  type: Packages
  url: packages/impart-security-packages.yml
- group: build
  href: https://artifacts.apis.io/impart-security/packages/impart-security-packages.yml
  title: ''
  type: SDKs
  url: packages/impart-security-packages.yml
- group: auth
  href: https://artifacts.apis.io/impart-security/authentication/impart-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/impart-security-authentication.yml
- group: design
  href: https://artifacts.apis.io/impart-security/conformance/impart-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/impart-security-conformance.yml
- group: agent
  href: https://artifacts.apis.io/impart-security/well-known/impart-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/impart-security-well-known.yml
- group: auth
  href: https://artifacts.apis.io/impart-security/security/impart-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impart-security-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/impart-security/llms/impart-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/impart-security-llms.txt
- group: other
  href: https://artifacts.apis.io/impart-security/privacy/impart-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/impart-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/impart-security/compliance/impart-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/impart-security-compliance.yml
created: '2026-07-17'
description: Impart Security is a runtime security platform that unifies WAF, API security, and AI/LLM/agent/MCP protection on one inline enforcement engine. It analyzes the full request/response flow — headers, parameters, query strings, and bodies — models API behavior with machine learning, detects anomalies from a learned baseline, and takes inline mitigation actions (alert, block, behavioral rate limiting, deception, tarpits) before requests reach backend systems. Impart also auto-generates OpenAPI documentation from live traffic, integrates with gateways such as Kong, and ships a programmable rules engine managed as code via first-party Terraform and Pulumi providers against its v0 REST API. Founded by Jonathan DiVincenzo, Marc Harrison, and Brian Joe; backed by Madrona, CRV, 8-bit Capital, and Haystack. SOC 2 Type II certified and GDPR ready.
image: https://cdn.prod.website-files.com/69c2a371d79849d9c09b537d/6a086ac25135439db8499dee_64b88db668b71259bd9720385d8dde1e_Impart%20Open%20Graph.png
layout: provider
modified: '2026-10-06'
name: Impart Security
nav: Providers
network: true
overview: 'Impart Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, API Security, Runtime Protection, and WAF.


  Impart Security''s developer surface includes documentation, engineering blog, signup flow, support, authentication, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 22.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.64
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 23.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/impart-security/impart-security-2026-07-25T222144.png
security:
- kind: authentication
  name: Impart Security Authentication
  slug: impart-security-authentication
  summary_line: http-bearer · 1 scheme
- kind: domain-security
  name: Impart Security Domain Security
  slug: impart-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: impart-security
tags:
- Company
- Security
- API Security
- Runtime Protection
- WAF
- LLM Security
- AI Security
- MCP
- Agent Security
- Kong
- Governance
website: https://www.impart.ai/
---
