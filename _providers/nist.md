---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: National Institute of Standards and Technology (NIST) Agentic Access
  operation_count: 3
  slug: nist-agentic-access
  summary_line: 3 operations
api_count: 2
apis:
- description: Access to chemical and physical property data for thousands of chemical species.
  name: NIST Chemistry WebBook API
  slug: nist-chemistry-webbook-api
- description: Provides access to NIST's scientific and technical databases across multiple domains.
  name: NIST Data Gateway
  slug: nist-data-gateway
- description: Provides access to official NIST time services for time synchronization.
  name: NIST Time API
  slug: nist-time-api
- baseURL: https://services.nvd.nist.gov/rest/json
  baseurl_source: declared
  description: The Cves API from National Institute of Standards and Technology (NIST) — 1 operation(s) for cves.
  name: National Institute of Standards and Technology (NIST) Cves API
  slug: nist-cves-api
- baseURL: https://webbook.nist.gov/cgi
  baseurl_source: declared
  conformant_ops: 0
  description: Common Platform Enumeration
  name: National Institute of Standards and Technology (NIST) CPE API
  slug: nist-cpe-api
- baseURL: https://services.nvd.nist.gov/rest/json
  baseurl_source: declared
  conformant_ops: 1
  description: The CVE History API from National Institute of Standards and Technology (NIST), for cve history.
  name: National Institute of Standards and Technology (NIST) CVE History API
  slug: nist-cve-history-api
artifact_total: 20
collections:
- collection_type: open
  name: NIST NVD CVE Cvehistory API
  slug: open-nist-cvehistory-api
- collection_type: open
  name: NIST NVD CVE Cvehistory Cves API
  slug: open-nist-cves-api
- collection_type: open
  name: NIST NVD CVE API
  slug: open-nist-nvd-cve
common:
- group: design
  href: https://artifacts.apis.io/nist/rules/nist-rules.yml
  title: ''
  type: Spectral
  url: rules/nist-rules.yml
- group: design
  href: https://artifacts.apis.io/nist/json-ld/nist-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nist-context.jsonld
- group: design
  href: https://artifacts.apis.io/nist/vocabulary/nist-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nist-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nist/data-model/nist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nist-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nist/security/nist-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nist-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/nist/errors/nist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nist/conformance/nist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nist-conformance.yml
- group: other
  href: https://artifacts.apis.io/nist/overlays/nist-cve-history-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nist-cve-history-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nist/well-known/nist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nist-well-known.yml
- group: other
  href: https://artifacts.apis.io/nist/hosts/nist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nist-hosts.yml
- group: build
  href: https://artifacts.apis.io/nist/integrations/nist-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nist-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nist/vendors/nist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nist-vendors.yml
- group: build
  href: https://artifacts.apis.io/nist/packages/nist-packages.yml
  title: ''
  type: SDKs
  url: packages/nist-packages.yml
- group: build
  href: https://artifacts.apis.io/nist/packages/nist-packages.yml
  title: ''
  type: Packages
  url: packages/nist-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nist.gov/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nist.gov/news-events/news
- group: other
  title: ''
  type: Leadership
  url: https://www.nist.gov/director/leadership
- group: auth
  href: https://artifacts.apis.io/nist/security/nist-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nist-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/nist/plans/nist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nist-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nist/rate-limits/nist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nist-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nist/finops/nist-finops.yml
  title: ''
  type: FinOps
  url: finops/nist-finops.yml
- group: other
  href: https://artifacts.apis.io/nist/capabilities/nist-capability-edges.yml
  title: National Institute of Standards and Technology (NIST) Business Capability Map
  type: CapabilityMap
  url: capabilities/nist-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.nist.gov
- group: agent
  href: https://artifacts.apis.io/nist/agentic-access/nist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nist-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nist/security/nist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nist/authentication/nist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nist-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nist.gov/news-events/news/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usnistgov
- group: start
  title: ''
  type: Portal
  url: https://nvd.nist.gov/developers
- group: docs
  title: ''
  type: Documentation
  url: https://nvd.nist.gov/developers/vulnerabilities
created: '2024-01-01'
description: The National Institute of Standards and Technology (NIST) offers a broad suite of public APIs that provide programmatic access to its extensive scientific and technical resources. These include vulnerability databases, chemistry property data, time synchronization services, and a wide range of research datasets covering cybersecurity, measurements, standards, and more, enabling developers to integrate authoritative government data into applications.
finops:
- has_sources: true
  method: generated
  name: National Institute of Standards and Technology (NIST) Finops
  primary_unit: ''
  service_category: Government Open Data
  slug: nist-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nist.png
json_schemas:
- name: CveHistoryResponse
  property_count: 7
  slug: nist-cve-history-response
- name: CveResponse
  property_count: 7
  slug: nist-cve-response
jsonld:
- class_count: 2
  name: Nist Context
  property_count: 8
  slug: nist-context
layout: provider
modified: '2026-09-16'
name: National Institute of Standards and Technology (NIST)
nav: Providers
network: true
overview: 'National Institute of Standards and Technology (NIST) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cves API, CPE API, CVE History API, and 3 more. Tagged areas include Cybersecurity, Government, Measurements, Research, and Scientific Data.


  The National Institute of Standards and Technology (NIST) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  National Institute of Standards and Technology (NIST)''s developer surface includes authentication, engineering blog, developer portal, documentation, and 26 more developer resources.'
plans:
- name: National Institute of Standards and Technology (NIST) Plans Pricing
  plan_count: 2
  slug: nist-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: National Institute of Standards and Technology (NIST) Rate Limits
  slug: nist-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: National Institute of Standards and Technology (NIST) API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: nist-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 13.3
      score: 29.2
      weight: 0.15
    base: 36.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.67
  coverage:
    artifact_dirs: 30
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 27.9
    discoverability: 60.7
    operational_transparency: 21.4
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nist/nist-2026-06-20T190331.png
security:
- kind: authentication
  name: National Institute of Standards and Technology (NIST) Authentication
  slug: nist-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: National Institute of Standards and Technology (NIST) Domain Security
  slug: nist-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: National Institute of Standards and Technology (NIST) Vulnerability Disclosure
  slug: nist-vulnerability-disclosure
  summary_line: no policy recorded
slug: nist
tags:
- Cybersecurity
- Government
- Measurements
- Research
- Scientific Data
- Standards
website: https://www.nist.gov
---
