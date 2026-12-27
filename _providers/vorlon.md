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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://vorlon.io/saas-security-blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/vorlon/security/vorlon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vorlon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vorlon.io/
- group: company
  title: ''
  type: Blog
  url: https://vorlon.io/blog
- group: operate
  title: ''
  type: Support
  url: https://support.portal.vorlonsecurity.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vorlon.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vorlon.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vorlon.io/
- group: design
  href: https://artifacts.apis.io/vorlon/lifecycle/vorlon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vorlon-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/vorlon/security/vorlon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vorlon-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://vorlon.io/trust
- group: design
  href: https://artifacts.apis.io/vorlon/conformance/vorlon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vorlon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vorlon/mcp/vorlon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vorlon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vorlon/llms/vorlon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vorlon-llms.txt
- group: agent
  href: https://artifacts.apis.io/vorlon/well-known/vorlon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vorlon-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/vorlon/terms/vorlon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vorlon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vorlon/privacy/vorlon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vorlon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vorlon/compliance/vorlon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vorlon-compliance.yml
- group: other
  href: https://artifacts.apis.io/vorlon/eligibility/vorlon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vorlon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vorlon/ai-preferences/vorlon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vorlon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vorlon/data-license/vorlon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vorlon-data-license.yml
created: '2026-07-17'
description: Vorlon is an agentic ecosystem security platform that helps enterprises deploy AI agents and SaaS applications safely by protecting sensitive data in real time. The platform maps and monitors data flows between AI agents, enterprise applications, SaaS platforms, and cloud data stores, detecting threats, masking sensitive data in transit, and restricting agent access. Its patent-pending DataMatrix engine models the SaaS ecosystem — linking alerts, identities, APIs, data flows, and secrets — and a remote MCP server lets LLMs query security data and orchestrate investigations. Vorlon is backed by Accel and is SOC 2 Type II certified.
image: https://vorlon.io/hubfs/Images%20-%202026/Vorlon%20-%20Secure%20your%20agentic%20ecosystem%20OG%20min.png
layout: provider
mcp_servers:
- description: Vorlon ships a remote, plug-and-play MCP (Model Context Protocol) server that lets LLMs query the platform's security data, orchestrate investigations, and return contextual answers about a customer's
  name: Vorlon MCP Server
  slug: vorlon
modified: '2026-10-06'
name: Vorlon
nav: Providers
network: true
overview: 'Vorlon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, SaaS Security, AI Agents, and API Security.


  Vorlon''s developer surface includes engineering blog, support, and 19 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 20.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 14.3
  previous_composite: 21.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vorlon/vorlon-2026-09-02T170246.png
security:
- kind: domain-security
  name: Vorlon Domain Security
  slug: vorlon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Vorlon Trust Center
  slug: vorlon-trust-center
  summary_line: SOC 2 Type II
slug: vorlon
tags:
- Company
- Security
- SaaS Security
- AI Agents
- API Security
- Identity Security
- Threat Detection
- Compliance
website: https://vorlon.io/
---
