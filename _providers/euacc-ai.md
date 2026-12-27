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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EUACC provides a searchable catalogue of European funding programmes and related data via its MCP service.
  name: EUACC API
  slug: euacc-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/euacc-ai/llms/euacc-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/euacc-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/euacc-ai/well-known/euacc-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/euacc-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/euacc-ai/hosts/euacc-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/euacc-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/euacc-ai/vendors/euacc-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/euacc-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.euacc.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.euacc.ai/guides
- group: auth
  href: https://artifacts.apis.io/euacc-ai/security/euacc-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/euacc-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.euacc.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.euacc.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.euacc.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/euacc-ai/terms/euacc-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/euacc-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/euacc-ai/privacy/euacc-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/euacc-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/euacc-ai/eligibility/euacc-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/euacc-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/euacc-ai/ai-preferences/euacc-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/euacc-ai-ai-preferences.yml
coverage:
  checked: '2026-11-07'
  detail: The provider's MCP endpoint https://www.euacc.ai/api/mcp returns 401, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://www.euacc.ai/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-07'
description: EUACC (European AI Acceleration) is a platform that aggregates and curates European technology funding opportunities, investor networks, and innovation support resources. It provides a searchable catalogue of programmes, grants, and hubs, enabling startups and researchers to discover and apply for funding across the EU. The service integrates with the MCP ecosystem, offering AI‑enhanced insights and connections to accelerate growth and collaboration within the European tech landscape.
image: https://www.euacc.ai/logo.png
layout: provider
modified: '2026-11-07'
name: EUACC
nav: Providers
network: true
overview: 'EUACC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Funding, Europe, Tech, Investor, and Innovation.


  EUACC''s developer surface includes documentation and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EUACC Authentication
  slug: euacc-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EUACC Domain Security
  slug: euacc-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: euacc-ai
tags:
- Funding
- Europe
- Tech
- Investor
- Innovation
website: https://www.euacc.ai/
---
