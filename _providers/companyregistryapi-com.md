---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CompanyRegistryAPI.com (Coragrid) Agentic Access
  operation_count: 2
  slug: companyregistryapi-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Public API providing searchable company data without requiring an API key.
  name: Company Registry API
  slug: company-registry-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/companyregistryapi-com/agentic-access/companyregistryapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/companyregistryapi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/companyregistryapi-com/rules/companyregistryapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/companyregistryapi-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/companyregistryapi-com/authentication/companyregistryapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/companyregistryapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/companyregistryapi-com/conformance/companyregistryapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/companyregistryapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/companyregistryapi-com/llms/companyregistryapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/companyregistryapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/companyregistryapi-com/hosts/companyregistryapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/companyregistryapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/companyregistryapi-com/vendors/companyregistryapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/companyregistryapi-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.companyregistryapi.com`
- group: auth
  href: https://artifacts.apis.io/companyregistryapi-com/security/companyregistryapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/companyregistryapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://companyregistryapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://companyregistryapi.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://companyregistryapi.com/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://companyregistryapi.com/api.md
- group: operate
  title: ''
  type: Support
  url: https://companyregistryapi.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://companyregistryapi.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://companyregistryapi.com/terms-of-service
created: '2026-12-02'
description: CompanyRegistryAPI.com (Coragrid) offers a free, read‑only company registry API that provides searchable company data by name or identifier without requiring an API key. The service mirrors Coragrid’s public data, delivering consistent field names and permanent IDs across its three endpoints for company search, officer lookup, and basic company details. It is intended for developers needing quick access to corporate information for research, compliance, or integration purposes, with optional upgrade paths for full Coragrid credentials.
layout: provider
modified: '2026-12-02'
name: CompanyRegistryAPI.com (Coragrid)
nav: Providers
network: true
overview: 'CompanyRegistryAPI.com (Coragrid) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company Data, Search, Registry, Free Tier, and International.


  The CompanyRegistryAPI.com (Coragrid) catalog on APIs.io includes 1 Spectral governance ruleset.


  CompanyRegistryAPI.com (Coragrid)''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 11 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: CompanyRegistryAPI.com (Coragrid) API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: companyregistryapi-com-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 23.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.46
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.2
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.7
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CompanyRegistryAPI.com (Coragrid) Authentication
  slug: companyregistryapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CompanyRegistryAPI.com (Coragrid) Domain Security
  slug: companyregistryapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: companyregistryapi-com
tags:
- Company Data
- Search
- Registry
- Free Tier
- International
- JSON
- Coragrid
website: https://companyregistryapi.com/
---
