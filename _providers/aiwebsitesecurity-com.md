---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides security analysis tools via MCP endpoint.
  name: AI Website Security API
  slug: ai-website-security-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/aiwebsitesecurity-com/plans/aiwebsitesecurity-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiwebsitesecurity-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://aiwebsitesecurity.com/confidentialite
- group: agent
  href: https://artifacts.apis.io/aiwebsitesecurity-com/llms/aiwebsitesecurity-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiwebsitesecurity-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiwebsitesecurity-com/mcp/aiwebsitesecurity-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiwebsitesecurity-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aiwebsitesecurity-com/well-known/aiwebsitesecurity-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aiwebsitesecurity-com-security.txt
- group: agent
  href: https://artifacts.apis.io/aiwebsitesecurity-com/well-known/aiwebsitesecurity-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiwebsitesecurity-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiwebsitesecurity-com/hosts/aiwebsitesecurity-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiwebsitesecurity-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiwebsitesecurity-com/vendors/aiwebsitesecurity-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiwebsitesecurity-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aiwebsitesecurity-com/security/aiwebsitesecurity-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aiwebsitesecurity-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aiwebsitesecurity-com/security/aiwebsitesecurity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiwebsitesecurity-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiwebsitesecurity.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://aiwebsitesecurity.com/tarifs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiwebsitesecurity.com/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiwebsitesecurity.com/mentions-legales
- group: commercial
  href: https://artifacts.apis.io/aiwebsitesecurity-com/terms/aiwebsitesecurity-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiwebsitesecurity-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiwebsitesecurity-com/eligibility/aiwebsitesecurity-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiwebsitesecurity-com-eligibility.yml
created: '2026-11-01'
description: AI Website Security provides AI‑driven analysis and protection for websites, automatically verifying the provenance of every file on a site. It monitors changes, detects unauthorized modifications, offers real‑time alerts, and can restore sites to a verified state without installing software. Services include file‑justification, continuous monitoring, breach detection, and automated remediation, available in French, English and German.
image: https://aiwebsitesecurity.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at scan.aiwebsitesecurity.com.
  name: AI Website Security MCP Server
  slug: aiwebsitesecurity-com-mcp-yml
modified: '2026-11-01'
name: AI Website Security
nav: Providers
network: true
overview: 'AI Website Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Artificial Intelligence, Websites, Monitoring, and Compliance.


  AI Website Security''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: AI Website Security Plans Pricing
  plan_count: 5
  slug: aiwebsitesecurity-com-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.85
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiwebsitesecurity-com/aiwebsitesecurity-com-2026-12-08T191832.png
security:
- kind: domain-security
  name: AI Website Security Domain Security
  slug: aiwebsitesecurity-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Website Security Vulnerability Disclosure
  slug: aiwebsitesecurity-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aiwebsitesecurity-com
tags:
- Security
- Artificial Intelligence
- Websites
- Monitoring
- Compliance
website: https://aiwebsitesecurity.com/
---
