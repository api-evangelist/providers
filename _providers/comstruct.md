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
  band: agent-aware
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/comstruct/security/comstruct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comstruct-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/comstruct/security/comstruct-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/comstruct-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/comstruct/llms/comstruct-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comstruct-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.comstruct.com
- group: start
  title: ''
  type: Login
  url: https://app.comstruct.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comstruct.com/bedingungen-und-konditionen
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comstruct.com/datenschutzerklaerung
- group: commercial
  href: https://artifacts.apis.io/comstruct/terms/comstruct-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comstruct-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comstruct/privacy/comstruct-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comstruct-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comstruct/eligibility/comstruct-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comstruct-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comstruct/ai-preferences/comstruct-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comstruct-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comstruct/data-license/comstruct-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comstruct-data-license.yml
created: '2026-07-17'
description: Comstruct is a Munich-based construction technology company that provides AI-powered agents to automate the procurement of construction materials. Its platform runs the full procurement workflow from the bill of materials (Leistungsverzeichnis) through supplier inquiry, offer comparison, contract negotiation, digital delivery notes, AI-based invoice verification, and sustainability reporting. Customers include HOCHTIEF, Implenia, Marti, and Leonhard Weiss. Comstruct is backed by GV (Google Ventures). As of enrichment the company publishes no public developer portal, API reference, or OpenAPI definition; this profile is maintained in the API Evangelist network from its public web presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/comstruct.png
layout: provider
mcp_servers:
- description: Remote MCP server at developer.comstruct.com over HTTP; 3 tools listed.
  name: Comstruct MCP Server
  slug: comstruct
modified: '2026-07-18'
name: Comstruct
nav: Providers
network: true
overview: Comstruct is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Construction, Construction Technology, and Procurement.
random_paper: 36
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/comstruct/comstruct-2026-07-25T210213.png
security:
- kind: domain-security
  name: Comstruct Domain Security
  slug: comstruct-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Comstruct Trust Center
  slug: comstruct-trust-center
  summary_line: trust center published
slug: comstruct
tags:
- Company
- Enterprise
- Construction
- Construction Technology
- Procurement
- Supply Chain
- Invoice Automation
- Fintech
- Artificial Intelligence
- Germany
website: https://www.comstruct.com
---
