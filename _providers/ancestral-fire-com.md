---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The AncestralFire MCP server: its address, how sign-in works, every tool it offers and what each one does, its cards, its limits and its privacy rules.'
  name: AncestralFire MCP
  slug: ancestralfire-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ancestral-fire-com/plans/ancestral-fire-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ancestral-fire-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ancestral-fire-com/security/ancestral-fire-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ancestral-fire-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ancestral-fire-com/llms/ancestral-fire-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ancestral-fire-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ancestral-fire-com/mcp/ancestral-fire-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ancestral-fire-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ancestral-fire-com/well-known/ancestral-fire-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ancestral-fire-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ancestral-fire-com/well-known/ancestral-fire-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ancestral-fire-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ancestral-fire-com/hosts/ancestral-fire-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ancestral-fire-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ancestral-fire-com/vendors/ancestral-fire-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ancestral-fire-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ancestral-fire.com/guides
- group: auth
  href: https://artifacts.apis.io/ancestral-fire-com/security/ancestral-fire-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ancestral-fire-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ancestral-fire-com/security/ancestral-fire-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ancestral-fire-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ancestral-fire.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://ancestral-fire.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://ancestral-fire.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://ancestral-fire.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ancestral-fire.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ancestral-fire.com/privacy
- group: commercial
  href: https://artifacts.apis.io/ancestral-fire-com/terms/ancestral-fire-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ancestral-fire-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ancestral-fire-com/privacy/ancestral-fire-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ancestral-fire-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ancestral-fire-com/eligibility/ancestral-fire-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ancestral-fire-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ancestral-fire-com/ai-preferences/ancestral-fire-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ancestral-fire-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ancestral-fire-com/data-license/ancestral-fire-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ancestral-fire-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 404
    url: https://ancestral-fire.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AncestralFire is an AI‑powered genealogy platform that lets users import their family tree from FamilySearch or upload a genealogy file, then explore each ancestor’s life story, view historical context, and discover missing connections. The service presents facts with source citations, offers interactive maps and timelines, and prompts users for clarification when records are ambiguous. It aims to make family history research accessible, transparent, and engaging for anyone interested in their heritage.
image: https://ancestral-fire.com/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at ancestral-fire.com.
  name: AncestralFire MCP Server
  slug: ancestral-fire-com-mcp-yml
modified: '2026-11-01'
name: AncestralFire
nav: Providers
network: true
overview: 'AncestralFire is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Genealogy, Family Tree, Ancestry, Artificial Intelligence, and History.


  AncestralFire''s developer surface includes documentation, getting-started guide, support, pricing, and 18 more developer resources.'
plans:
- name: AncestralFire Plans Pricing
  plan_count: 3
  slug: ancestral-fire-com-plans-pricing
random_paper: 28
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 27.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ancestral-fire-com/ancestral-fire-com-2026-12-08T192215.png
security:
- kind: domain-security
  name: AncestralFire Domain Security
  slug: ancestral-fire-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AncestralFire Vulnerability Disclosure
  slug: ancestral-fire-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ancestral-fire-com
tags:
- Genealogy
- Family Tree
- Ancestry
- Artificial Intelligence
- History
website: https://ancestral-fire.com/
---
