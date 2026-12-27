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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: naifgravity-com Agentic Access
  operation_count: 4
  slug: naifgravity-com-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://naifgravity.com
  baseurl_source: declared
  description: The X402 API from naifgravity-com — 4 operation(s) for x402.
  name: naifgravity-com X402 API
  slug: naifgravity-com-x402-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/naifgravity-com/mcp/naifgravity-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/naifgravity-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/naifgravity-com/agentic-access/naifgravity-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/naifgravity-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/naifgravity-com/rules/naifgravity-com-rules.yml
  title: ''
  type: Spectral
  url: rules/naifgravity-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/naifgravity-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://naifgravity.com/trust
- group: design
  href: https://artifacts.apis.io/naifgravity-com/errors/naifgravity-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/naifgravity-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/naifgravity-com/conformance/naifgravity-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naifgravity-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/naifgravity-com/llms/naifgravity-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naifgravity-com-llms.txt
- group: other
  href: https://artifacts.apis.io/naifgravity-com/a2a/naifgravity-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/naifgravity-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/naifgravity-com/hosts/naifgravity-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naifgravity-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/naifgravity-com/vendors/naifgravity-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/naifgravity-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://naifgravity.com/status
- group: auth
  href: https://artifacts.apis.io/naifgravity-com/security/naifgravity-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/naifgravity-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/naifgravity-com/security/naifgravity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naifgravity-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naifgravity.com/
created: '2026-10-30'
description: NAIF Gravity provides technical services for APIs, webhooks, and AI agents, offering diagnostic, repair, and automation solutions. Their platform includes a catalog of services, free tools, and enterprise offerings, with transparent pricing and a focus on evidence‑first troubleshooting. The site hosts documentation, terms, a privacy policy and a trust center. NAIF Gravity publishes its security controls and explicitly states that it does not hold SOC 2 or ISO 27001 certification.
image: https://naifgravity.com/naif-gravity-logo.png
layout: provider
modified: '2026-10-30'
name: naifgravity-com
nav: Providers
network: true
overview: 'naifgravity-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: X402 API. Tagged areas include Company, Webhook, Artificial Intelligence, and Technical Services.


  The naifgravity-com catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: naifgravity-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: naifgravity-com-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.25
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 1.7
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/naifgravity-com/naifgravity-com-2026-11-03T135947.png
security:
- kind: domain-security
  name: naifgravity-com Domain Security
  slug: naifgravity-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: naifgravity-com Trust Center
  slug: naifgravity-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: naifgravity-com-validate-normalize-analyze-json
  slug: naifgravity-com-validate-normalize-analyze-json
  url: https://artifacts.apis.io/naifgravity-com/skills/naifgravity-com-validate-normalize-analyze-json.md
slug: naifgravity-com
tags:
- Company
- Webhook
- Artificial Intelligence
- Technical Services
website: https://naifgravity.com/
---
