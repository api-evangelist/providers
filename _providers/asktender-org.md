---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for accessing procurement data and tender opportunities as documented in the guides.
  name: askTender API
  slug: asktender-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/asktender-org/plans/asktender-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asktender-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/asktender-org/llms/asktender-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asktender-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/asktender-org/mcp/asktender-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/asktender-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/asktender-org/well-known/asktender-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asktender-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/asktender-org/hosts/asktender-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asktender-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/asktender-org/vendors/asktender-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asktender-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asktender.org/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asktender.org/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://asktender.org/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://asktender.org/guides
- group: auth
  href: https://artifacts.apis.io/asktender-org/security/asktender-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asktender-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asktender.org/
- group: commercial
  href: https://artifacts.apis.io/asktender-org/terms/asktender-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asktender-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asktender-org/privacy/asktender-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asktender-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asktender-org/eligibility/asktender-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asktender-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asktender-org/ai-preferences/asktender-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asktender-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/asktender-org/data-license/asktender-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asktender-org-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation pages exist but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://asktender.org/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: askTender is a global procurement platform that connects businesses with public tender opportunities across more than 120 countries. It aggregates tender data, provides intelligence, and offers services to help companies find, qualify, and submit bids for government contracts. The platform includes pricing plans for various business sizes and offers an API for integration with enterprise workflows.
image: https://asktender.org/og.png?v=5
layout: provider
mcp_servers:
- description: Remote MCP server at asktender.org.
  name: askTender MCP Server
  slug: asktender-org-mcp-yml
modified: '2026-11-01'
name: askTender
nav: Providers
network: true
overview: 'askTender is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, Government, B2B, Software-as-a-Service, and Marketplace.


  askTender''s developer surface includes pricing, documentation, and 15 more developer resources.'
plans:
- name: askTender Plans Pricing
  plan_count: 4
  slug: asktender-org-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 13.3
      score: 14.1
      weight: 0.15
    base: 22.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.85
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asktender-org/asktender-org-2026-12-08T193013.png
security:
- kind: domain-security
  name: askTender Domain Security
  slug: asktender-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: asktender-org
tags:
- Procurement
- Government
- B2B
- Software-as-a-Service
- Marketplace
website: https://asktender.org/
---
