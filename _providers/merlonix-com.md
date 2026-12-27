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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Merlonix Agentic Access
  operation_count: 23
  slug: merlonix-com-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.merlonix.com
  baseurl_source: declared
  description: Fired alerts and their lifecycle state.
  name: Merlonix Alerts API
  slug: merlonix-com-alerts-api
- baseURL: https://api.merlonix.com
  baseurl_source: declared
  description: Monitored domains, hostnames, and certificates.
  name: Merlonix Assets API
  slug: merlonix-com-assets-api
- baseURL: https://api.merlonix.com
  baseurl_source: declared
  description: Alert notification channels (email, webhooks, SMS, PagerDuty, …).
  name: Merlonix Channels API
  slug: merlonix-com-channels-api
- baseURL: https://api.merlonix.com
  baseurl_source: declared
  description: SSL and DNS check history (30-day hot window).
  name: Merlonix Checks API
  slug: merlonix-com-checks-api
- baseURL: https://api.merlonix.com
  baseurl_source: declared
  description: Client buckets that group assets.
  name: Merlonix Clients API
  slug: merlonix-com-clients-api
- baseURL: https://api.merlonix.com
  baseurl_source: declared
  description: Per-client public status pages.
  name: Merlonix Status pages API
  slug: merlonix-com-status-pages-api
artifact_total: 24
asyncapis:
- description: ''
  name: Merlonix Com Webhooks
  slug: merlonix-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/merlonix-com/capabilities/merlonix-com-capability-edges.yml
  title: Merlonix Business Capability Map
  type: CapabilityMap
  url: capabilities/merlonix-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/merlonix-com/agentic-access/merlonix-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/merlonix-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/merlonix-com/plans/merlonix-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/merlonix-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/merlonix-com/rules/merlonix-com-rules.yml
  title: ''
  type: Spectral
  url: rules/merlonix-com-rules.yml
- group: design
  href: https://artifacts.apis.io/merlonix-com/json-ld/merlonix-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/merlonix-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/merlonix-com/vocabulary/merlonix-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/merlonix-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/merlonix-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/merlonix-com/asyncapi/merlonix-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/merlonix-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/merlonix-com/data-model/merlonix-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/merlonix-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/merlonix-com/changelog/merlonix-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/merlonix-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/merlonix-com/authentication/merlonix-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/merlonix-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/merlonix-com/errors/merlonix-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/merlonix-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/merlonix-com/conformance/merlonix-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merlonix-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/merlonix-com/llms/merlonix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merlonix-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/merlonix-com/mcp/merlonix-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/merlonix-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/merlonix-com/hosts/merlonix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/merlonix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/merlonix-com/vendors/merlonix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/merlonix-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://merlonix.com/help/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://merlonix.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://merlonix.com/help/
- group: auth
  title: ''
  type: Security
  url: https://merlonix.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://merlonix.com/legal/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.merlonix.com/login/?from=marketing
- group: start
  title: ''
  type: GettingStarted
  url: https://merlonix.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/merlonix-com/security/merlonix-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/merlonix-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/merlonix-com/security/merlonix-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/merlonix-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/merlonix-com/security/merlonix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merlonix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merlonix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://merlonix.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://merlonix.com/pricing/
- group: auth
  title: ''
  type: Compliance
  url: https://merlonix.com/compliance/
- group: build
  title: ''
  type: Tools
  url: https://merlonix.com/tools/
- group: company
  title: ''
  type: Blog
  url: https://merlonix.com/blog/
- group: operate
  title: ''
  type: Changelog
  url: https://merlonix.com/changelog/
created: '2026-11-18'
description: Merlonix provides autonomous monitoring for digital agencies, offering a unified dashboard to track SSL certificate expiry, DNS drift, and upstream vendor outages across all client sites. The platform helps agencies proactively detect and resolve infrastructure issues, ensuring reliable service delivery and security for their clients.
image: https://merlonix.com/og-image.png
json_schemas:
- name: Alert
  property_count: 21
  slug: merlonix-com-alert
- name: AssetCreate
  property_count: 33
  slug: merlonix-com-asset-create
- name: Asset
  property_count: 45
  slug: merlonix-com-asset
- name: AssetUpdate
  property_count: 31
  slug: merlonix-com-asset-update
- name: DnsCheck
  property_count: 15
  slug: merlonix-com-dns-check
- name: SslCheck
  property_count: 20
  slug: merlonix-com-ssl-check
jsonld:
- class_count: 22
  name: Merlonix Com Context
  property_count: 127
  slug: merlonix-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.merlonix.com.
  name: Merlonix MCP Server
  slug: merlonix-com-mcp-yml
modified: '2026-11-18'
name: Merlonix
nav: Providers
network: true
overview: 'Merlonix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Alerts API, Assets API, Channels API, and 3 more. Tagged areas include Monitoring, Uptime, TLS, DNS, and Alerting.


  The Merlonix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Merlonix''s developer surface includes changelog, authentication, support, getting-started guide, documentation, pricing, tooling, and 27 more developer resources.'
plans:
- name: Merlonix Plans Pricing
  plan_count: 6
  slug: merlonix-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Merlonix API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 4
    warn: 3
  slug: merlonix-com-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.85
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 77.4
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/merlonix-com/merlonix-com-2026-12-08T230819.png
security:
- kind: authentication
  name: Merlonix Authentication
  slug: merlonix-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Merlonix Domain Security
  slug: merlonix-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Merlonix Vulnerability Disclosure
  slug: merlonix-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Merlonix Trust Center
  slug: merlonix-com-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: merlonix-com-create-and-retrieve-asset
  slug: merlonix-com-create-and-retrieve-asset
  url: https://artifacts.apis.io/merlonix-com/skills/merlonix-com-create-and-retrieve-asset.md
- name: merlonix-com-manage-client
  slug: merlonix-com-manage-client
  url: https://artifacts.apis.io/merlonix-com/skills/merlonix-com-manage-client.md
slug: merlonix-com
tags:
- Monitoring
- Uptime
- TLS
- DNS
- Alerting
- AI Triage
- Agency Tools
website: https://merlonix.com/
---
