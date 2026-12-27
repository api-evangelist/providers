---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SmartAdvocate API (no public machine‑readable specification found).
  name: SmartAdvocate API
  slug: smartadvocate-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/smartadvocate/mcp/smartadvocate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smartadvocate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smartadvocate/well-known/smartadvocate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartadvocate-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartadvocate/hosts/smartadvocate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartadvocate-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartadvocate/vendors/smartadvocate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartadvocate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartadvocate.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartadvocate.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.smartadvocate.com/
- group: auth
  href: https://artifacts.apis.io/smartadvocate/security/smartadvocate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartadvocate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartadvocate.com/
- group: operate
  title: ''
  type: Support
  url: https://www.smartadvocate.com/support
- group: commercial
  href: https://artifacts.apis.io/smartadvocate/terms/smartadvocate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartadvocate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartadvocate/privacy/smartadvocate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smartadvocate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smartadvocate/eligibility/smartadvocate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartadvocate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smartadvocate/ai-preferences/smartadvocate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smartadvocate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smartadvocate/data-license/smartadvocate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartadvocate-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Developer portal https://dev.smartadvocate.com/ returns a generic placeholder page with no API documentation or machine‑readable spec.
  evidence:
  - status: 200
    url: https://dev.smartadvocate.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: SmartAdvocate provides award‑winning legal case management software serving over 20,000 legal professionals nationwide, including solo practitioners and large litigation firms. The cloud‑based and on‑premise platform offers automated client intake, workflow automation, document management with merge codes, batch scanning, integrated calendaring, deadline tracking, customizable dashboards, reporting, billing, invoicing, a client portal, mobile apps, and AI‑powered SmartIntelligence tools for summarization, translation, and transcription.
image: https://cdn.prod.website-files.com/65a3f5312672e379fd7c7e4d/65d408d3d8b67f4dedd8d23c_SmartAdvocate-2024%20%284%29.webp
layout: provider
mcp_servers:
- description: Remote MCP server at dev.smartadvocate.com.
  name: SmartAdvocate MCP Server
  slug: smartadvocate-mcp-yml
modified: '2026-10-28'
name: SmartAdvocate
nav: Providers
network: true
overview: 'SmartAdvocate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Case Management, Software, Litigation, and Cloud.


  SmartAdvocate''s developer surface includes documentation, support, and 13 more developer resources.'
random_paper: 30
rate_limits:
- limit_count: 0
  name: SmartAdvocate Rate Limits
  slug: smartadvocate-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smartadvocate/smartadvocate-2026-11-03T143336.png
security:
- kind: authentication
  name: SmartAdvocate Authentication
  slug: smartadvocate-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SmartAdvocate Domain Security
  slug: smartadvocate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartadvocate
tags:
- Legal Tech
- Case Management
- Software
- Litigation
- Cloud
website: https://smartadvocate.com/
---
