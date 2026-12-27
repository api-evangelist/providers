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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tropia.pl
  baseurl_source: declared
  description: Programistyczny dostęp do danych rejestrowych KRS, powiązań, sprawozdań finansowych, pomocy publicznej i kontraktów publicznych.
  name: tropia.pl API
  slug: tropia-pl-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tropia-pl/mcp/tropia-pl-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/tropia-pl-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/tropia-pl/conformance/tropia-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tropia-pl-conformance.yml
- group: other
  href: https://artifacts.apis.io/tropia-pl/overlays/tropia-pl-openapi-overlay.yml
  title: ''
  type: Overlay
  url: overlays/tropia-pl-openapi-overlay.yml
- group: agent
  href: https://artifacts.apis.io/tropia-pl/llms/tropia-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tropia-pl-llms.txt
- group: other
  href: https://artifacts.apis.io/tropia-pl/hosts/tropia-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tropia-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/tropia-pl/vendors/tropia-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tropia-pl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tropia-pl/security/tropia-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tropia-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tropia.pl/
- group: docs
  title: ''
  type: Documentation
  url: https://tropia.pl/api/dokumentacja
- group: docs
  title: ''
  type: APIReference
  url: https://api.tropia.pl/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tropia.pl/regulamin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tropia.pl/polityka-prywatnosci
- group: commercial
  title: ''
  type: Pricing
  url: https://tropia.pl/premium/kup
- group: commercial
  href: https://artifacts.apis.io/tropia-pl/terms/tropia-pl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tropia-pl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tropia-pl/privacy/tropia-pl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tropia-pl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tropia-pl/eligibility/tropia-pl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tropia-pl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tropia-pl/ai-preferences/tropia-pl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tropia-pl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tropia-pl/data-license/tropia-pl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tropia-pl-data-license.yml
created: '2026-10-20'
description: Tropia.pl provides programmatic access to Polish public register data, including company registration (KRS), relationships, financial statements, public aid, and public contracts. The API offers a prepaid model where request costs are returned in response headers, with free error responses for not‑found entities. Documentation and authentication details are available on the site, and the service targets developers needing comprehensive corporate data for analysis and compliance.
image: https://tropia.pl/og-home-v1.png
layout: provider
modified: '2026-10-20'
name: tropia-pl
nav: Providers
network: true
overview: 'tropia-pl is listed with 1 API on the [APIs.io](https://apis.io/) network: tropia.pl API. Tagged areas include Company, Data, Poland, Finance, and Public Records.


  tropia-pl''s developer surface includes documentation, API reference, pricing, and 15 more developer resources.'
random_paper: 0
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 29.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tropia-pl/tropia-pl-2026-11-03T145103.png
security:
- kind: domain-security
  name: tropia-pl Domain Security
  slug: tropia-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tropia-pl
tags:
- Company
- Data
- Poland
- Finance
- Public Records
website: https://tropia.pl/
---
