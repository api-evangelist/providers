---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenLaws Agentic Access
  operation_count: 28
  slug: openlaws-agentic-access
  summary_line: 28 operations
api_count: 1
apis:
- baseURL: https://api.openlaws.us
  baseurl_source: declared
  description: Courts issue Opinions and belong to a Jurisdiction.
  name: OpenLaws Courts API
  slug: openlaws-courts-api
- baseURL: https://api.openlaws.us
  baseurl_source: declared
  description: All data (statutes, regulations, caselaw opinions) in OpenLaws are organized into jurisdictions. This allows you to scope searches and lookups to a specific state or federal jurisdiction (or both).
  name: OpenLaws Jurisdictions API
  slug: openlaws-jurisdictions-api
- baseURL: https://api.openlaws.us
  baseurl_source: declared
  description: Divisions represent the hierarchical documents that make up statutes, regulations, and constitutions. Each document has a 'path' which uniquely identifies the document and where it resides in the hier
  name: OpenLaws Law Divisions API
  slug: openlaws-law-divisions-api
- baseURL: https://api.openlaws.us
  baseurl_source: declared
  description: 'Laws represent a specific law type in a Jurisdiction. For example, Code of Federal Regulations belongs to the FED Jurisdiction and is represented by the law_key `FED-CFR`. Florida Statutes belongs to '
  name: OpenLaws Laws API
  slug: openlaws-laws-api
- baseURL: https://api.openlaws.us
  baseurl_source: declared
  description: Opinions represent published and unpublished case law opinions. Opinions belong to a Court and Jurisdiction.
  name: OpenLaws Opinions API
  slug: openlaws-opinions-api
artifact_total: 19
collections:
- collection_type: open
  name: OpenLaws API Documentation Courts API
  slug: open-openlaws-courts-api
- collection_type: open
  name: OpenLaws API Documentation Courts Jurisdictions API
  slug: open-openlaws-jurisdictions-api
- collection_type: open
  name: OpenLaws API Documentation Courts Law Divisions API
  slug: open-openlaws-law-divisions-api
- collection_type: open
  name: OpenLaws API Documentation Courts Laws API
  slug: open-openlaws-laws-api
- collection_type: open
  name: OpenLaws API Documentation Courts Opinions API
  slug: open-openlaws-opinions-api
- collection_type: open
  name: OpenLaws API Documentation
  slug: open-openlaws
common:
- group: other
  href: https://artifacts.apis.io/openlaws/capabilities/openlaws-capability-edges.yml
  title: OpenLaws Business Capability Map
  type: CapabilityMap
  url: capabilities/openlaws-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openlaws/agentic-access/openlaws-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openlaws-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openlaws/security/openlaws-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openlaws-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openlaws/authentication/openlaws-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openlaws-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://openlaws.us/
- group: docs
  title: ''
  type: Documentation
  url: https://openlaws.apidocumentation.com
- group: start
  title: ''
  type: GettingStarted
  url: https://openlaws.apidocumentation.com/guide/openlaws-legal-data-api
- group: start
  title: ''
  type: Signup
  url: https://1be187uhimk.typeform.com/to/PwYQaCu4
- group: operate
  title: ''
  type: ChangeLog
  url: https://openlaws.apidocumentation.com/guide/release-notes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openlaws.us/terms
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:team@openlaws.us
- group: commercial
  href: https://artifacts.apis.io/openlaws/plans/openlaws-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openlaws-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openlaws/rate-limits/openlaws-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openlaws-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openlaws/finops/openlaws-finops.yml
  title: ''
  type: FinOps
  url: finops/openlaws-finops.yml
- group: commercial
  href: https://artifacts.apis.io/openlaws/terms/openlaws-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openlaws-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openlaws/eligibility/openlaws-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openlaws-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openlaws/ai-preferences/openlaws-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openlaws-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openlaws/data-license/openlaws-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openlaws-data-license.yml
created: '2025-03-01'
description: OpenLaws is a Public Benefit Corporation that provides programmatic access to U.S. law text — federal and state statutes, regulations, constitutions, and case law — through a unified Legal Data API. The platform exposes keyword and citation search, hierarchical division retrieval, historical versions with redline comparisons, citation parsing and validation, and deep links to authoritative government sources. Coverage spans 53 U.S. jurisdictions (50 states + D.C. + Puerto Rico + Federal) with more than 4.3 million law sections under a single data model, targeted at RegTech, LegalTech, GRC / IRM, generative AI / RAG, and legal research workloads.
finops:
- has_sources: false
  method: generated
  name: OpenLaws Finops
  primary_unit: request
  service_category: API
  slug: openlaws-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openlaws.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openlaws.us over HTTP.
  name: OpenLaws MCP Server
  slug: openlaws
modified: '2026-05-21'
name: OpenLaws
nav: Providers
network: true
overview: 'OpenLaws publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Courts API, Jurisdictions API, Law Divisions API, and 2 more. Tagged areas include Legal, Law, Statutes, Regulations, and Constitutions.


  The OpenLaws catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenLaws'' developer surface includes authentication, documentation, getting-started guide, signup flow, changelog, and 13 more developer resources.'
plans:
- name: OpenLaws Plans Pricing
  plan_count: 3
  slug: openlaws-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: OpenLaws Rate Limits
  slug: openlaws-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: OpenLaws API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 2
    warn: 1
  slug: openlaws-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 13.3
      score: 10.4
      weight: 0.15
    base: 36.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.84
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 59.2
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/openlaws/openlaws-2026-06-20T191009.png
security:
- kind: authentication
  name: OpenLaws Authentication
  slug: openlaws-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenLaws Domain Security
  slug: openlaws-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openlaws
tags:
- Legal
- Law
- Statutes
- Regulations
- Constitutions
- Case Law
- Citations
- Search
- RAG
- Legal Tech
- RegTech
- Compliance
- GRC
- Government Data
website: https://openlaws.us/
---
