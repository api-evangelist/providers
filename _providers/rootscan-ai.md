---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rootscan Agentic Access
  operation_count: 2
  slug: rootscan-ai-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Remote MCP server over Streamable HTTP, with no authentication, that lets AI assistants run the free passive website security check (scan_website, get_scan_result), estimate which pentest tier fits an
  name: Rootscan MCP Server
  slug: mcp-server
- baseURL: https://app.rootscan.ai
  baseurl_source: declared
  description: The Scan API from Rootscan, for scan.
  name: Rootscan Scan API
  slug: rootscan-ai-scan-api
artifact_total: 14
common:
- group: start
  title: ''
  type: SignUp
  url: https://auth.rootscan.ai/sign-up?state=Fe26.2%2A1%2A7092467b6817dbacee8561de33f3aa9fa1b30eb4e959e15f98fd042c9fd32faf%2ADeRb_q-uaR_jT1J56p2gwA%2Akyjl6Vpc_FreIcBOPbMQx6A0zwIBDA2WZ0Mfzcqy25y39ZwjxGLrwIB5uTdGUn9nD6uOJk0DYkfbTPXgTOVLuqk4bEMPd6ah6UMNxKq1_FLd5nXN5xPO9oxdgB9veXU1KmIO7G5xYeqcdX47aIG4vi2lOiJAphMmvHkfmoYZz4Of9dwkP7ZPLnTuVMYjGWq_i8LNHugBDC8ODwzf4eQBJZhG-CMG9ZguWhnkEQIgrYXcCCRSjGTpCwSefye-HClq%2A1798162148018%2A0b2981f10373aecc063fa0955546ea2d0952b0c0a7cb3d11793c8ac64811554d%2ABsDnNf6rXXrWhByd2oPff0biVn22-jkMyAZwBHAUlkU~2&redirect_uri=https%3A%2F%2Fapp.rootscan.ai%2Fcallback&authorization_session_id=01MANCFGZBYK7P9HBH9M8PBD0Z
- group: agent
  href: https://artifacts.apis.io/rootscan-ai/agentic-access/rootscan-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rootscan-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rootscan-ai/rate-limits/rootscan-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rootscan-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rootscan-ai/plans/rootscan-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rootscan-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rootscan-ai/rules/rootscan-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rootscan-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rootscan-ai/json-ld/rootscan-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rootscan-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/rootscan-ai/vocabulary/rootscan-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rootscan-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rootscan-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rootscan-ai/data-model/rootscan-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rootscan-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/rootscan-ai/conventions/rootscan-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rootscan-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rootscan-ai/authentication/rootscan-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rootscan-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/rootscan-ai/errors/rootscan-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rootscan-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rootscan-ai/conformance/rootscan-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rootscan-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rootscan-ai/llms/rootscan-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rootscan-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/rootscan-ai/mcp/rootscan-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rootscan-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/rootscan-ai/well-known/rootscan-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rootscan-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/rootscan-ai/well-known/rootscan-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rootscan-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rootscan-ai/hosts/rootscan-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rootscan-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rootscan-ai/vendors/rootscan-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rootscan-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://rootscan.ai/security/
- group: docs
  title: ''
  type: APIReference
  url: https://rootscan.ai/mcp/
- group: auth
  href: https://artifacts.apis.io/rootscan-ai/security/rootscan-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rootscan-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rootscan-ai/security/rootscan-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rootscan-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rootscan.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rootscan.ai/docs/
- group: company
  title: ''
  type: Blog
  url: https://rootscan.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://rootscan.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rootscan.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rootscan.ai/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://rootscan.ai/docs/
- group: other
  title: ''
  type: Subprocessors
  url: https://rootscan.ai/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rootscan.ai/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://rootscan.ai/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://rootscan.ai/privacy/
created: '2026-12-24'
description: Rootscan (rootscan.ai) is an AI penetration testing product for small-business websites and web apps, sold by Shiprocket Inc (Delaware, USA). It offers a free, passive public website security check with no account, exposed to AI assistants through a remote MCP server (mcp.rootscan.ai/mcp) and to any client through a no-key GET endpoint that returns an A-F grade, prioritized findings and copy-paste fixes, plus paid, ownership-verified AI pentests priced per pentest. Not related to rootscan.io, a blockchain explorer.
image: https://rootscan.ai/assets/images/og-home-v3.png
json_schemas:
- name: ScanResult
  property_count: 16
  slug: rootscan-ai-scan-result
jsonld:
- class_count: 1
  name: Rootscan Ai Context
  property_count: 16
  slug: rootscan-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rootscan.ai over streamable HTTP; 4 tools listed.
  name: Rootscan MCP server
  slug: rootscan-site-check
modified: '2026-12-24'
name: Rootscan
nav: Providers
network: true
overview: 'Rootscan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Scan API, and 1 more. Tagged areas include Company, Security, Penetration Testing, Vulnerability Scanning, and Website Security.


  The Rootscan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rootscan''s developer surface includes signup flow, authentication, API reference, documentation, engineering blog, pricing, getting-started guide, and 27 more developer resources.'
plans:
- name: Rootscan Plans Pricing
  plan_count: 6
  slug: rootscan-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Rootscan Rate Limits
  slug: rootscan-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Rootscan API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: rootscan-ai-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 15.1
      score: 45.7
      weight: 0.15
    base: 51.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.96
  coverage:
    artifact_dirs: 24
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.8
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Rootscan Authentication
  slug: rootscan-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rootscan Domain Security
  slug: rootscan-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rootscan Vulnerability Disclosure
  slug: rootscan-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rootscan Trust Center
  slug: rootscan-ai-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: run-free-website-security-scan
  slug: rootscan-ai-run-free-website-security-scan
  url: https://artifacts.apis.io/rootscan-ai/skills/rootscan-ai-run-free-website-security-scan.md
slug: rootscan-ai
tags:
- Company
- Security
- Penetration Testing
- Vulnerability Scanning
- Website Security
- MCP
- AI Agents
website: https://rootscan.ai/
---
