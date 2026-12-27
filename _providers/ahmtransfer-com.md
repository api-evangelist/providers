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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ahmtransfer-com/llms/ahmtransfer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ahmtransfer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ahmtransfer-com/mcp/ahmtransfer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ahmtransfer-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ahmtransfer-com/hosts/ahmtransfer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ahmtransfer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ahmtransfer-com/vendors/ahmtransfer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ahmtransfer-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ahmtransfer.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://ahmtransfer.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ahmtransfer.com/privacy/
- group: auth
  href: https://artifacts.apis.io/ahmtransfer-com/security/ahmtransfer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ahmtransfer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ahmtransfer.com/
- group: commercial
  href: https://artifacts.apis.io/ahmtransfer-com/terms/ahmtransfer-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ahmtransfer-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ahmtransfer-com/privacy/ahmtransfer-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ahmtransfer-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ahmtransfer-com/eligibility/ahmtransfer-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ahmtransfer-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ahmtransfer-com/ai-preferences/ahmtransfer-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ahmtransfer-com-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: The provider's website offers no machine‑readable API specification despite having a public site.
  evidence:
  - status: 200
    url: https://ahmtransfer.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AHM Transfer provides VIP airport transfer services in Alanya, Antalya, and Gazipaşa, offering fixed per‑vehicle pricing for routes such as Gazipaşa Airport to Alanya Center (€45) and Antalya Airport to Side (€45). Customers can quickly reserve via WhatsApp, with 24/7 service and a fleet of comfortable vehicles. The company emphasizes reliable, door‑to‑door transportation for travelers seeking convenient, premium transfers between major Turkish airports and resort destinations.
image: https://ahmtransfer.com/fleet-1.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at ahmtransfer.com.
  name: AHM Transfer MCP Server
  slug: ahmtransfer-com-mcp-yml
modified: '2026-11-01'
name: AHM Transfer
nav: Providers
network: true
overview: 'AHM Transfer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, VIP Transfer, Airport Shuttle, Turkey, and Travel.


  AHM Transfer''s developer surface includes support and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 12.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ahmtransfer-com/ahmtransfer-com-2026-12-08T091958.png
security:
- kind: domain-security
  name: AHM Transfer Domain Security
  slug: ahmtransfer-com-domain-security
  summary_line: TLSv1.3
slug: ahmtransfer-com
tags:
- Transportation
- VIP Transfer
- Airport Shuttle
- Turkey
- Travel
website: https://ahmtransfer.com/
---
